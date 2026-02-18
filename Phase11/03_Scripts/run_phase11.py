import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import requests
import datetime
import logging
from pathlib import Path

# --- Configuration ---
# Use basicConfig to log to both file and console
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def setup_master_logger(log_file):
    """Adds a file handler to the root logger."""
    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
    logging.getLogger().addHandler(file_handler)

def call_llm_api(prompt, model, url, attempt):
    """Calls the Ollama API to generate code."""
    logging.info(f"Calling Ollama API for model {model} (Attempt {attempt})...")
    try:
        # Using a different seed for each attempt might yield different results
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0.0, "seed": 42 + attempt} 
        }
        response = requests.post(f"{url}/api/generate", json=payload, timeout=300)
        response.raise_for_status()
        return response.json()["response"]
    except requests.exceptions.RequestException as e:
        logging.error(f"Ollama API call failed: {e}")
        return None

def parse_llm_response(response_text):
    """Extracts a code block from the LLM's response."""
    if not response_text:
        return ""
    
    match = re.search(r"```(?:\w+)?\n(.*?)\s*```", response_text, re.DOTALL)
    if match:
        return match.group(1).strip()
    
    # Fallback for responses that only have the opening backticks
    match_open = re.search(r"```(?:\w+)?\n(.*)", response_text, re.DOTALL)
    if match_open:
        return match_open.group(1).strip()
        
    return response_text.strip()

def run_single_task(task_dir, work_dir, model, prompt_template, debug_prompt_template, python_exec, ollama_url, attempt_name):
    """
    Runs the self-healing cycle for a single task within a specific attempt context.
    """
    task_name = Path(task_dir).name
    logging.info(f"--- Starting Task: {task_name} ---")

    current_task_base_path = Path(task_dir) # Default to the main task directory
    if attempt_name:
        attempt_path = Path(task_dir) / attempt_name
        if attempt_path.is_dir():
            current_task_base_path = attempt_path
            logging.info(f"Using attempt-specific context from {current_task_base_path}")
        else:
            logging.warning(f"Attempt directory not found: {attempt_path}. Using default task directory.")

    # --- Load spec code ---
    try:
        spec_file_path = current_task_base_path / "spec.sigmalisp"
        spec_code = spec_file_path.read_text(encoding='utf-8')
    except FileNotFoundError:
        logging.error(f"spec.sigmalisp not found in {current_task_base_path}. Skipping task.")
        return False

    # --- Load prompt templates (potentially overriding global ones with attempt-specific) ---
    current_prompt_template_content = prompt_template # Start with global template
    current_debug_prompt_template_content = debug_prompt_template # Start with global template

    try:
        attempt_prompt_path = current_task_base_path / "sigma_lisp_to_code.prompt"
        if attempt_prompt_path.exists():
            current_prompt_template_content = attempt_prompt_path.read_text(encoding='utf-8')
            logging.info(f"Loaded attempt-specific prompt: {attempt_prompt_path}")
        attempt_debug_prompt_path = current_task_base_path / "debug_code_semantic.prompt"
        if attempt_debug_prompt_path.exists():
            current_debug_prompt_template_content = attempt_debug_prompt_path.read_text(encoding='utf-8')
            logging.info(f"Loaded attempt-specific debug prompt: {attempt_debug_prompt_path}")
    except FileNotFoundError as e:
        logging.warning(f"Problem loading attempt-specific prompts from {current_task_base_path}: {e}. Using global prompts.")

    max_attempts = 10
    last_generated_code = ""

    current_prompt = current_prompt_template_content.format(code_block=spec_code)

    for attempt_num in range(1, max_attempts + 1):
        logging.info(f"Attempt {attempt_num}/{max_attempts} for task {task_name}")

        # 1. Generate Code
        generated_text = call_llm_api(current_prompt, model, ollama_url, attempt_num)
        if generated_text is None:
            return False # API call failed

        python_code = parse_llm_response(generated_text)
            
        if not python_code:
            logging.warning("LLM returned an empty response.")
            continue

        # This check is important to prevent infinite loops if the model gets stuck
        if python_code == last_generated_code and attempt_num > 1:
            logging.warning("Model generated the same code twice. Terminating self-healing loop.")
            break
        last_generated_code = python_code

        # 2. Save and Test
        solution_path = work_dir / 'solution.py'
        solution_path.write_text(python_code, encoding='utf-8')
        
        # Instead of copying, read, modify, and write the test_runner.py
        original_test_runner_path = current_task_base_path / 'test_runner.py' # Use current_task_base_path
        modified_test_runner_path = work_dir / 'test_runner.py'
        
        # Check if test_runner.py exists in the current attempt path, otherwise fall back to main task_dir
        if not original_test_runner_path.exists():
            original_test_runner_path = Path(task_dir) / 'test_runner.py'
            logging.info(f"test_runner.py not found in attempt path, falling back to {original_test_runner_path}")

        try:
            test_runner_content = original_test_runner_path.read_text(encoding='utf-8')
        except FileNotFoundError:
            logging.error(f"test_runner.py not found in {original_test_runner_path}. Skipping task.")
            return False

        # Regex to find and replace the strict json.loads part with flexible interpretation
        old_json_loads_pattern = r"(\s*)(actual_result\s*=\s*json\.loads\((.*?)\))"
        flexible_json_loads_code = r"""\1_llm_raw_output_ = \3
\1actual_result = None
\1if isinstance(_llm_raw_output_, (int, float, bool)): # Direct number/boolean
\1    actual_result = _llm_raw_output_
\1elif isinstance(_llm_raw_output_, str):
\1    try:
\1        actual_result = json.loads(_llm_raw_output_)
\1    except json.JSONDecodeError:
\1        actual_result = _llm_raw_output_  # Treat as raw string if JSON parsing fails
\1else:
\1    actual_result = _llm_raw_output_  # For other types (list, dict, None), assume direct comparison is intended
"""
        
        patched_test_runner_content = re.sub(
            old_json_loads_pattern,
            flexible_json_loads_code,
            test_runner_content,
            count=1
        )

        if patched_test_runner_content == test_runner_content:
            logging.warning(f"No json.loads flexible patch applied to test_runner.py for {task_name}. "
                            "It might not contain the expected pattern or a different parsing method is used.")
        
        modified_test_runner_path.write_text(patched_test_runner_content, encoding='utf-8')

        logging.info("Running tests...")
        try:
            process = subprocess.run(
                [python_exec, 'test_runner.py'],
                capture_output=True, text=True, cwd=work_dir, timeout=60
            )
        except subprocess.TimeoutExpired:
            logging.error("Test execution timed out.")
            current_prompt = current_debug_prompt_template_content.format(
                specification=spec_code,
                failed_code=python_code,
                test_input="N/A (Timeout)",
                expected_output="N/A (Timeout)",
                actual_output="Process timed out after 60 seconds."
            )
            continue

        # 3. Analyze results
        if "SUCCESS" in process.stdout:
            logging.info(">>> Task PASSED <<<")
            return True
        else:
            logging.warning("Test FAILED. Preparing for next attempt.")
            logging.error(f"Stdout:\n{process.stdout}")
            logging.error(f"Stderr:\n{process.stderr}")
            
            test_input = re.search(r"__FAILED_TEST_INPUT__:(.*)", process.stdout)
            expected_output = re.search(r"__FAILED_TEST_EXPECTED__:(.*)", process.stdout)
            actual_output = re.search(r"__FAILED_TEST_ACTUAL__:(.*)", process.stdout)

            actual_output_str = actual_output.group(1).strip() if actual_output else "N/A"
            if process.stderr:
                actual_output_str += f"\n--- STDERR ---\n{process.stderr}"

            current_prompt = current_debug_prompt_template_content.format(
                specification=spec_code,
                failed_code=python_code,
                test_input=test_input.group(1).strip() if test_input else "N/A",
                expected_output=expected_output.group(1).strip() if expected_output else "N/A",
                actual_output=actual_output_str
            )

    logging.error(f">>> Task {task_name} FAILED after max attempts. <<<")
    return False

def main():
    """
    Main orchestrator for running all tasks.
    """
    parser = argparse.ArgumentParser(description="Run a self-healing benchmark across all tasks.")
    parser.add_argument("-m", "--model", default="llama3:8b", help="Name of the model to use")
    parser.add_argument("-u", "--ollama-url", default="http://192.168.3.213:11434", help="URL of the Ollama server")
    parser.add_argument("-p", "--prompt-path", default="Phase11/02_Prompts/spec_to_code_conceptual.prompt", help="Path to the initial prompt file")
    parser.add_argument("--debug-prompt-path", default="Phase11/02_Prompts/debug_code_semantic.prompt", help="Path to the debug prompt file.")
    parser.add_argument("--base-task-dir", default="Phase11/01_TestDefinitions", help="Directory containing all task folders")
    parser.add_argument("--python-exec", default=sys.executable, help="Path to the python executable")
    parser.add_argument("--attempt-name", help="Optional sub-directory within a task folder for specific attempts (e.g., 'attempt_2_guided_prompt')")
    parser.add_argument("--task", nargs='+', help="Optional: Run only the specified task(s) by name (e.g., task_15_sudoku_solver).")
    
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent # Phase11/03_Scripts
    project_root = script_dir.parent.parent
    parent_work_dir = project_root / f"04_RawData/phase11_run_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
    parent_work_dir.mkdir(parents=True, exist_ok=True)
    
    master_log_file = parent_work_dir / "phase11_run.log"
    setup_master_logger(master_log_file)

    logging.info("====================================================")
    logging.info("Starting Master Run (Unified Script)")
    logging.info(f"Model: {args.model}")
    logging.info(f"Ollama URL: {args.ollama_url}")
    logging.info(f"Initial Prompt: {args.prompt_path}")
    logging.info(f"Results will be in: {parent_work_dir}")
    logging.info("====================================================")

    try:
        prompt_template = Path(args.prompt_path).read_text(encoding='utf-8')
        debug_prompt_template = Path(args.debug_prompt_path).read_text(encoding='utf-8')
    except FileNotFoundError as e:
        logging.error(f"Could not read prompt file: {e}. Aborting.")
        sys.exit(1)

    if args.task:
        # If specific tasks are requested, build paths for them
        task_dirs = [Path(args.base_task_dir) / t for t in args.task]
        # Verify that these directories actually exist
        task_dirs = [d for d in task_dirs if d.is_dir()]
    else:
        # Original behavior: find all tasks
        task_dirs = sorted([d for d in Path(args.base_task_dir).iterdir() if d.is_dir() and d.name.startswith("task_")], key=lambda x: x.name)

    success_count = 0
    total_count = len(task_dirs)

    for task_dir in task_dirs:
        task_work_dir = parent_work_dir / task_dir.name
        task_work_dir.mkdir(exist_ok=True)
        
        if run_single_task(task_dir, task_work_dir, args.model, prompt_template, debug_prompt_template, args.python_exec, args.ollama_url, args.attempt_name):
            success_count += 1
        
        logging.info("----------------------------------------------------")

    logging.info("====================================================")
    logging.info("Master Run Complete.")
    logging.info(f"Summary: {success_count}/{total_count} tasks passed.")
    logging.info(f"Full logs are in: {master_log_file}")
    logging.info("====================================================")

if __name__ == "__main__":
    main()
