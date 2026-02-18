import argparse
import json
import os
import re
import subprocess
import pathlib
import datetime
import requests


def call_llm_api(prompt, model_name, api_url):
    print(f"--- Calling Ollama API for model {model_name} ---", flush=True)
    try:
        payload = {
            "model": model_name,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0.0, "seed": 42}
        }
        response = requests.post(f"{api_url}/api/generate", json=payload, timeout=300)
        response.raise_for_status()
        response_json = response.json()
        return response_json.get("response", "")
    except requests.exceptions.RequestException as e:
        print(f"!!! API Call Error: {e}", flush=True)
        return f"API_ERROR: {e}"
    except json.JSONDecodeError as e:
        print(f"!!! API JSON Decode Error: {e}", flush=True)
        return f"JSON_DECODE_ERROR: {e}"

def parse_llm_response(response_text, language="python"):
    try:
        start_marker = f"```{language}"
        start_index = response_text.find(start_marker)
        if start_index == -1:
            start_marker = "```"
            start_index = response_text.find(start_marker)
        if start_index == -1:
            return response_text
        end_marker = "```"
        end_index = response_text.find(end_marker, start_index + len(start_marker))
        if end_index == -1:
            return response_text[start_index + len(start_marker):].strip()
        return response_text[start_index + len(start_marker):end_index].strip()
    except Exception:
        return response_text

def run_test_validation(code_to_test, test_runner_path, python_exec):
    with open(test_runner_path, "r") as f:
        test_runner_content = f.read()
    full_script_content = code_to_test + "\n\n" + test_runner_content
    temp_script_path = pathlib.Path.cwd() / "temp_test_run.py"
    with open(temp_script_path, "w") as f:
        f.write(full_script_content)
    try:
        process = subprocess.run([python_exec, str(temp_script_path)], capture_output=True, text=True, timeout=30)
        return {"passed": "SUCCESS" in process.stdout, "output": process.stdout, "error": process.stderr}
    finally:
        if os.path.exists(temp_script_path):
            os.remove(temp_script_path)

def run_normalizer(code_content, python_exec):
    print(f"    Running normalizer script...", flush=True)
    normalizer_script_path = "03_Scripts/normalize_code.py"
    try:
        process = subprocess.run(
            [python_exec, normalizer_script_path],
            input=code_content,
            capture_output=True,
            text=True,
            timeout=10,
            check=True
        )
        # stderr from the normalizer is used for logging which rules fired
        if process.stderr:
            print(f"    Normalizer Log: {process.stderr.strip()}", flush=True)
        return process.stdout
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as e:
        print(f"!!! Normalizer script failed: {e}", flush=True)
        return code_content # Return original code if normalizer fails

def main():
    parser = argparse.ArgumentParser(description="Run a single cycle of the Phase 9 programmatic normalization benchmark.")
    parser.add_argument("--model", required=True, help="Name of the LLM to use.")
    parser.add_argument("--cycle-num", required=True, type=int, help="Current cycle number (1-10).")
    parser.add_argument("--run-id", required=True, help="Unique ID for this experimental run.")
    parser.add_argument("--input-file", required=True, help="Path to the input file (either .py or .sigmalisp).")
    parser.add_argument("--output-dir", required=True, help="Directory to save results and artifacts.")
    parser.add_argument("--python-exec", default="python3", help="Path to the python executable for validation.")
    parser.add_argument("--api-url", default="http://192.168.3.213:11434", help="Ollama API URL.")
    
    args = parser.parse_args()
    output_dir = pathlib.Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"  Cycle {args.cycle_num}: Starting [Phase 9: Programmatic Normalization Strategy]...", flush=True)

    steps = []
    final_status = "CYCLE_ERROR"
    
    try:
        input_path = pathlib.Path(args.input_file)
        input_content = input_path.read_text()
        
        if input_path.suffix == '.py':
            direction = "code_to_spec"
            prompt_template_path = pathlib.Path("02_Prompts/code_to_sigma_lisp.prompt")
            output_extension = ".sigmalisp"
            response_lang = "lisp"
        else:
            direction = "spec_to_code"
            prompt_template_path = pathlib.Path("02_Prompts/spec_to_code_conceptual.prompt")
            output_extension = ".py"
            response_lang = "python"
        
        prompt_template = prompt_template_path.read_text()
        prompt = prompt_template.replace('{code_block}', input_content)
        
        raw_response = call_llm_api(prompt, args.model, args.api_url)
        clean_output = parse_llm_response(raw_response, language=response_lang)
        
        step_1_data = {"step_name": direction, "prompt": prompt, "raw_response": raw_response, "clean_output": clean_output}
        steps.append(step_1_data)

        validation_passed = False
        if direction == "spec_to_code":
            # --- PHASE 9: NORMALIZATION STEP ---
            normalized_code = run_normalizer(clean_output, args.python_exec)
            normalization_step_data = {"step_name": "normalization", "original_code": clean_output, "normalized_code": normalized_code}
            steps.append(normalization_step_data)
            
            print(f"    Cycle {args.cycle_num}: Validating NORMALIZED code...", flush=True)
            validation_result = run_test_validation(normalized_code, "01_TestDefinitions/alternating_subsequence_processor/test_runner.py", args.python_exec)
            normalization_step_data["validation"] = validation_result # Attach validation to the normalization step
            
            if validation_result["passed"]:
                validation_passed = True
                output_for_next_cycle = normalized_code
                print(f"    Cycle {args.cycle_num}: Normalized code validation PASSED.", flush=True)
            else:
                print(f"    Cycle {args.cycle_num}: Normalized code validation FAILED. Attempting self-correction on ORIGINAL code...", flush=True)
                full_error_output = f"{validation_result['output']}\n{validation_result['error']}"
                
                test_input_match = re.search(r"__FAILED_TEST_INPUT__:(.*)", full_error_output)
                expected_output_match = re.search(r"__FAILED_TEST_EXPECTED__:(.*)", full_error_output)
                actual_output_match = re.search(r"__FAILED_TEST_ACTUAL__:(.*)", full_error_output)
                failed_test_input = test_input_match.group(1).strip() if test_input_match else "N/A"
                expected_output = expected_output_match.group(1).strip() if expected_output_match else "N/A"
                actual_output = actual_output_match.group(1).strip() if actual_output_match else "N/A"

                self_correction_prompt_template = pathlib.Path("02_Prompts/self_correction_phase6.prompt").read_text()
                # Feed the ORIGINAL code to the correction prompt
                self_correction_prompt = self_correction_prompt_template.replace('__FAILED_TEST_INPUT__', failed_test_input)
                self_correction_prompt = self_correction_prompt.replace('__FAILED_TEST_EXPECTED__', expected_output)
                self_correction_prompt = self_correction_prompt.replace('__FAILED_TEST_ACTUAL__', actual_output)
                self_correction_prompt = self_correction_prompt.replace('__PYTEST_ERROR__', full_error_output)

                healed_raw_response = call_llm_api(self_correction_prompt, args.model, args.api_url)
                healed_code = parse_llm_response(healed_raw_response, language="python")
                
                heal_step_data = {"step_name": "structured_self_correction", "prompt": self_correction_prompt, "raw_response": healed_raw_response, "clean_output": healed_code}
                steps.append(heal_step_data)

                # We could even normalize the healed code, but for now, just validate it
                print(f"    Cycle {args.cycle_num}: Re-validating healed code...", flush=True)
                healed_validation_result = run_test_validation(healed_code, "01_TestDefinitions/alternating_subsequence_processor/test_runner.py", args.python_exec)
                heal_step_data["validation"] = healed_validation_result

                if healed_validation_result["passed"]:
                    validation_passed = True
                    output_for_next_cycle = healed_code
                    print(f"    Cycle {args.cycle_num}: Self-correction SUCCESSFUL.", flush=True)
                else:
                    print(f"    Cycle {args.cycle_num}: Self-correction FAILED.", flush=True)
        else: # code_to_spec direction
            validation_passed = True
            output_for_next_cycle = clean_output

        # Save output for next cycle and final results
        output_filename = f"cycle_{args.cycle_num}_output{output_extension}"
        output_path = output_dir / output_filename
        output_path.write_text(clean_output)
        final_status = "CYCLE_SUCCESS" if validation_passed else "CYCLE_FAILURE"

    except Exception as e:
        print(f"  Cycle {args.cycle_num}: An unexpected error occurred: {e}", flush=True)
        final_status = "CYCLE_ERROR"
        steps.append({"error": str(e)})

    result_data = {"args": vars(args), "timestamp": datetime.datetime.now().isoformat(), "status": final_status, "steps": steps}
    result_path = output_dir / f"cycle_{args.cycle_num}_result.json"
    result_path.write_text(json.dumps(result_data, indent=4))
    
    print(f"__STATUS__{final_status}", flush=True)
    print(f"__NEXT_INPUT__{output_path}", flush=True)
    print(f"  Cycle {args.cycle_num}: Finished with status {final_status}.", flush=True)

if __name__ == "__main__":
    main()
