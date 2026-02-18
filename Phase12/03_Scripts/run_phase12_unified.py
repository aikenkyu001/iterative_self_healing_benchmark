import argparse
import re
import subprocess
import sys
import requests
import datetime
import logging
from pathlib import Path
import textwrap

# --- Configuration ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def setup_master_logger(log_file):
    """Adds a file handler to the root logger."""
    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
    logging.getLogger().addHandler(file_handler)



def call_llm_api(prompt, model, url, attempt, temperature=0.0):
    """Calls the Ollama API to generate code or spec."""
    logging.info(f"Calling Ollama API for model {model} (Attempt {attempt}, Temperature {temperature})...")
    try:
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": temperature} 
        }
        logging.info(f"Sending request to Ollama API for model {model}...")
        response = requests.post(f"{url}/api/generate", json=payload, timeout=300)
        response.raise_for_status()
        logging.info(f"Received response from Ollama API for model {model}.")
        return response.json()["response"]
    except requests.exceptions.RequestException as e:
        logging.error(f"Ollama API call failed: {e}")
        return None

def parse_llm_response(response_text, lang="python"):
    """Extracts a code block from the LLM's response, removing markdown tags,
    or returns the entire response if no code block is found."""
    if not response_text:
        return ""
    match = re.search(r"```(?:\w+)?\n(.*?)\n```", response_text, re.DOTALL)
    if match:
        return match.group(1).strip()
    if response_text.startswith("```python"):
        response_text = response_text[len("```python"):].lstrip('\n')
    elif response_text.startswith("```lisp"):
        response_text = response_text[len("```lisp"):].lstrip('\n')
    elif response_text.startswith("```"):
        response_text = response_text[len("```"):].lstrip('\n')
    if response_text.endswith("```"):
        response_text = response_text[:-len("```")].rstrip('\n')
    return response_text.strip()

def run_single_task(task_dir, work_dir, model, code_gen_model, spec_to_code_prompt_path, debug_prompt_path, python_exec, ollama_url, 
                      generated_spec_path, code_gen_temperature, test_timeout):
    """
    Runs the self-healing cycle for a single task within a specific attempt context,
    starting from a generated Sigma-Lisp spec.
    """
    task_name = Path(task_dir).name
    logging.info(f"--- Starting Code Generation and Testing for Task: {task_name} ---")

    try:
        spec_code = Path(generated_spec_path).read_text(encoding='utf-8')
    except FileNotFoundError:
        logging.error(f"Generated spec not found at {generated_spec_path}. Skipping task.")
        return False, None, f"Generated spec not found at {generated_spec_path}"

    try:
        task_specific_spec_to_code_path = task_dir / "spec_to_code.prompt"
        if task_specific_spec_to_code_path.exists():
            spec_to_code_prompt_template = task_specific_spec_to_code_path.read_text(encoding='utf-8')
            logging.info(f"Using task-specific spec_to_code.prompt for {task_name}: {task_specific_spec_to_code_path}")
        else:
            spec_to_code_prompt_template = Path(spec_to_code_prompt_path).read_text(encoding='utf-8')
            logging.info(f"Using general spec_to_code_conceptual.prompt for {task_name}: {spec_to_code_prompt_path}")
        debug_prompt_template_content = Path(debug_prompt_path).read_text(encoding='utf-8')
        debug_prompt_short_template_content = Path(debug_prompt_path.parent / "debug_code_semantic_short.prompt").read_text(encoding='utf-8')
    except FileNotFoundError as e:
        logging.error(f"Could not read prompt file: {e}. Aborting task.")
        return False, spec_code, f"Could not read prompt file: {e}"

    max_attempts = 10
    last_generated_code = ""
    consecutive_same_code_count = 0
    current_prompt_for_code_gen = spec_to_code_prompt_template

    for attempt_num in range(1, max_attempts + 1):
        logging.info(f"Code Generation Attempt {attempt_num}/{max_attempts} for task {task_name}")

        generated_text = call_llm_api(current_prompt_for_code_gen, code_gen_model, ollama_url, attempt_num, temperature=code_gen_temperature)
        if generated_text is None:
            return False, spec_code, "LLM API call failed during code generation."

        full_python_code = parse_llm_response(generated_text, lang="python")
        if not full_python_code:
            logging.warning("LLM returned an empty Python function code response.")
            continue

        if full_python_code == last_generated_code and attempt_num > 1:
            consecutive_same_code_count += 1
        else:
            consecutive_same_code_count = 0
        last_generated_code = full_python_code

        if consecutive_same_code_count >= 2:
            logging.error("Model generated the same code three times in a row. Terminating self-healing loop.")
            return False, spec_code, "Model generated the same healed code three times in a row."
        
        additional_feedback_for_prompt = ""
        if consecutive_same_code_count == 1:
            logging.warning("Model generated the same healed code twice. Adding special feedback for the next attempt.")
            additional_feedback_for_prompt = "\n**IMPORTANT FEEDBACK:** You have generated the exact same code as the previous failed attempt. This indicates a flawed logic. You MUST try a different approach instead of repeating the same mistake.\n"

        solution_path = work_dir / 'solution.py'
        solution_path.write_text(full_python_code, encoding='utf-8')
        
        original_test_runner_path = task_dir / 'test_runner.py' 
        modified_test_runner_path = work_dir / 'test_runner.py'
        
        if not original_test_runner_path.exists():
            logging.error(f"test_runner.py not found in {original_test_runner_path}. Skipping task.")
            return False, spec_code, f"test_runner.py not found in {original_test_runner_path}"

        try:
            test_runner_content = original_test_runner_path.read_text(encoding='utf-8')
        except FileNotFoundError:
            logging.error(f"test_runner.py not found in {original_test_runner_path}. Skipping task.")
            return False, spec_code, f"test_runner.py not found in {original_test_runner_path}"

        old_json_loads_pattern = r"(\s*)(actual_result\s*=\s*json\.loads\((.*?)\))"
        flexible_json_loads_code = r"""\1_llm_raw_output_ = \3
            actual_result = None
            if isinstance(_llm_raw_output_, (int, float, bool)):
                actual_result = _llm_raw_output_
            elif isinstance(_llm_raw_output_, str):
                try:
                    actual_result = json.loads(_llm_raw_output_)
                except json.JSONDecodeError:
                    actual_result = _llm_raw_output_
            else:
                actual_result = _llm_raw_output_
"""
        patched_test_runner_content = re.sub(old_json_loads_pattern, flexible_json_loads_code, test_runner_content, count=1)
        modified_test_runner_path.write_text(patched_test_runner_content, encoding='utf-8')

        logging.info("Running tests...")
        try:
            process = subprocess.run([python_exec, 'test_runner.py'], capture_output=True, text=True, cwd=work_dir, timeout=test_timeout)
        except subprocess.TimeoutExpired:
            logging.error("Test execution timed out.")
            return False, spec_code, f"Test execution timed out after {test_timeout} seconds."

        if "SUCCESS" in process.stdout:
            logging.info(">>> Task PASSED <<<")
            return True, None, None
        else:
            logging.warning("Test FAILED. Preparing for next attempt.")
            error_details = f"Stdout:\n{process.stdout}\nStderr:\n{process.stderr}"
            logging.error(error_details)
            
            test_input_match = re.search(r"__FAILED_TEST_INPUT__:(.*)", process.stdout)
            expected_output_match = re.search(r"__FAILED_TEST_EXPECTED__:(.*)", process.stdout)
            actual_output_match = re.search(r"__FAILED_TEST_ACTUAL__:(.*)", process.stdout)

            actual_output_str = actual_output_match.group(1).strip() if actual_output_match else "N/A"
            if process.stderr:
                actual_output_str += f"\n--- STDERR ---\n{process.stderr}"
            
            if test_input_match and expected_output_match:
                current_prompt_for_code_gen = debug_prompt_template_content.format(
                    specification=spec_code,
                    failed_code=full_python_code,
                    test_input=test_input_match.group(1).strip(),
                    expected_output=expected_output_match.group(1).strip(),
                    actual_output=actual_output_str,
                    additional_feedback=additional_feedback_for_prompt
                )
            else:
                error_message = f"Test failed. Full output:\n{error_details}"
                current_prompt_for_code_gen = debug_prompt_short_template_content.format(
                    specification=spec_code,
                    failed_code=full_python_code,
                    error_message=error_message,
                    additional_feedback=additional_feedback_for_prompt
                )
            
    logging.error(f">>> Task {task_name} FAILED after max attempts. <<<")
    return False, spec_code, "Max attempts reached in self-healing loop."

def main():
    """
    Main orchestrator for running all tasks: NL -> Sigma-Lisp -> Python Code -> Test.
    """
    parser = argparse.ArgumentParser(description="Run a full NL-to-Code-to-Test self-healing benchmark.")
    parser.add_argument("-m", "--model", default=None, help="If specified, run only this model for spec generation, otherwise try all sorted models.")
    parser.add_argument("--code-gen-model", default="gemma3:12b", help="Name of the LLM to use for CODE generation and healing.")
    parser.add_argument("-u", "--ollama-url", default="http://10.5.42.169:11434", help="URL of the Ollama server.")
    parser.add_argument("--base-task-dir", default="./01_TestDefinitions", help="Directory containing task folders.")
    parser.add_argument("--python-exec", default=sys.executable, help="Path to the python executable.")
    parser.add_argument("--task", nargs='+', help="Optional: Run only the specified task(s) by name.")
    parser.add_argument("--test-timeout", type=int, default=30, help="Timeout for test execution.")

    # Hardcoded paths to prompts relative to Phase12 directory
    script_dir = Path(__file__).resolve().parent
    phase_root_dir = script_dir.parent
    grammar_prompt_path = phase_root_dir / "02_Prompts" / "sigma_lisp_grammar.prompt"
    nl_to_spec_template_path = phase_root_dir / "02_Prompts" / "NL_to_sigma_lisp.prompt"
    spec_to_code_conceptual_path = phase_root_dir / "02_Prompts" / "spec_to_code_conceptual.prompt"
    debug_code_semantic_path = phase_root_dir / "02_Prompts" / "debug_code_semantic.prompt"
    verify_lisp_template_path = phase_root_dir / "02_Prompts" / "verify_lisp_spec.prompt"
    
    args = parser.parse_args()

    project_root = phase_root_dir.parent
    args.base_task_dir = phase_root_dir / "01_TestDefinitions"

    if args.model:
        ollama_models_to_try = [args.model]
    else:
        # Fallback to a default list if no model is specified
        ollama_models_to_try = ['gemma3:12b']
    
    parent_work_dir = project_root / f"04_RawData/phase12_run_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
    parent_work_dir.mkdir(parents=True, exist_ok=True)
    
    master_log_file = parent_work_dir / "phase12_run.log"
    setup_master_logger(master_log_file)

    logging.info("=" * 50)
    logging.info("Starting Full NL-to-Code-to-Test Workflow (Phase 12)")
    logging.info(f"Spec Gen Models to try: {ollama_models_to_try}")
    logging.info(f"Code Gen Model: {args.code_gen_model}")
    logging.info(f"Ollama URL: {args.ollama_url}")
    logging.info(f"Results will be in: {parent_work_dir}")
    logging.info("=" * 50)

    try:
        nl_to_spec_grammar = grammar_prompt_path.read_text(encoding='utf-8')
    except FileNotFoundError as e:
        logging.error(f"Could not read core grammar prompt file: {e}. Aborting.")
        sys.exit(1)

    task_dirs = sorted([d for d in args.base_task_dir.iterdir() if d.is_dir() and (d / "description.txt").exists()])
    if args.task:
        task_dirs = [d for d in task_dirs if d.name in args.task]

    if not task_dirs:
        logging.error(f"No tasks found in {args.base_task_dir} matching the criteria. Aborting.")
        sys.exit(1)

    success_count = 0
    total_count = len(task_dirs)

    for task_dir in task_dirs:
        task_name = task_dir.name
        task_work_dir = parent_work_dir / task_name
        task_work_dir.mkdir(exist_ok=True)
        task_passed = False

        for model_name in ollama_models_to_try:
            if task_passed: break
            logging.info(f"--- Attempting Task: '{task_name}' with Spec Gen Model: '{model_name}' ---")
            
            last_generated_spec_code = ""
            spec_gen_max_attempts = 3
            last_failed_spec = "None"
            last_failure_reason = "None"
            
            for spec_attempt_num in range(1, spec_gen_max_attempts + 1):
                logging.info(f"--- Generating Sigma-Lisp Spec for Task: {task_name} (Model: {model_name}, Attempt: {spec_attempt_num}/{spec_gen_max_attempts}) ---")
                
                nl_description_path = task_dir / "description.txt"
                if not nl_description_path.exists():
                    logging.error(f"NL description not found for {task_name}. Skipping.")
                    break

                nl_description_content = nl_description_path.read_text(encoding='utf-8')
                
                current_nl_to_spec_template_path = nl_to_spec_template_path
                # Logic for selecting task-specific prompts can be added here if needed

                try:
                    nl_to_spec_template = current_nl_to_spec_template_path.read_text(encoding='utf-8')
                except FileNotFoundError:
                    logging.error(f"Could not read NL-to-Spec prompt file {current_nl_to_spec_template_path}. Skipping model.")
                    break

                last_failed_spec_feedback = ""
                if last_failed_spec != "None":
                    last_failed_spec_feedback = f"\n---\n**Previous Attempt Feedback:**\n{last_failure_reason}\n**Previous Flawed Sigma-Lisp Spec:**\n```lisp\n{last_failed_spec}\n```\n---"

                full_nl_to_spec_prompt = nl_to_spec_template.format(
                    sigma_lisp_grammar=nl_to_spec_grammar,
                    natural_language_description=nl_description_content,
                    last_failed_spec_feedback=last_failed_spec_feedback
                )

                raw_llm_spec_response = call_llm_api(full_nl_to_spec_prompt, model_name, args.ollama_url, spec_attempt_num, temperature=1.0)
                if not raw_llm_spec_response:
                    logging.error(f"Failed to get Sigma-Lisp spec from LLM for {task_name}.")
                    continue

                generated_spec_code = parse_llm_response(raw_llm_spec_response, lang="lisp")
                if not generated_spec_code or generated_spec_code == last_generated_spec_code:
                    if not generated_spec_code: logging.warning("LLM returned an empty spec.")
                    else: logging.error("LLM generated the same spec twice. Breaking.")
                    break
                last_generated_spec_code = generated_spec_code

                # --- Step 2: Verify the generated Lisp Spec (BYPASSED) ---
                logging.warning("Lisp verification step is being SKIPPED as per user request.")
                verification_response = "Bypassed"
                
                if "PROBLEMS_FOUND" in verification_response:
                    logging.warning(f"Lisp Verifier found problems:\n{verification_response}")
                    last_failed_spec = generated_spec_code
                    last_failure_reason = f"The Lisp Verifier found issues with the generated spec:\n{verification_response}"
                    continue
                
                logging.info("Lisp Verifier approved the spec (or was bypassed).")
                
                # --- Step 3: Lisp-to-Python and Test ---
                temp_generated_spec_path = task_work_dir / "spec.sigmalisp"
                temp_generated_spec_path.write_text(generated_spec_code, encoding='utf-8')

                success, failed_spec_from_cycle, failure_msg = run_single_task(
                    task_dir, task_work_dir, model_name, args.code_gen_model,
                    spec_to_code_conceptual_path, debug_code_semantic_path, 
                    args.python_exec, args.ollama_url, 
                    temp_generated_spec_path, code_gen_temperature=0.0,
                    test_timeout=args.test_timeout
                )
                
                if success:
                    success_count += 1
                    task_passed = True
                    break
                else:
                    last_failed_spec = failed_spec_from_cycle or generated_spec_code
                    last_failure_reason = f"The Lisp-to-Python cycle failed. Reason: {failure_msg}"
                    logging.warning(last_failure_reason)

            if not task_passed:
                logging.error(f">>> Task {task_name} FAILED after max attempts. <<<")
    
    logging.info("=" * 50)
    logging.info("Master Run Complete.")
    logging.info(f"Summary: {success_count}/{total_count} tasks passed.")
    logging.info(f"Full logs are in: {master_log_file}")
    logging.info("=" * 50)

if __name__ == "__main__":
    main()
