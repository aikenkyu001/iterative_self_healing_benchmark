import argparse
import json
import os
import re
import subprocess
import pathlib
import datetime
import requests


def call_llm_api(prompt, model_name, api_url, attempt_type="initial"):
    print(f"--- Calling Ollama API for model {model_name} ({attempt_type}) ---", flush=True)
    seed = 42
    if "retry" in attempt_type: # Use a different seed for retry attempts
        seed = 1337
    
    try:
        payload = {
            "model": model_name,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0.0, "seed": seed}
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

def validate_analysis_structure(analysis_text):
    # Check for presence of "Step 1:", "Step 2:", "Step 3:"
    # This is a weak check, but better than none.
    return "Step 1:" in analysis_text and "Step 2:" in analysis_text and "Step 3:" in analysis_text


def main():
    parser = argparse.ArgumentParser(description="Run a single cycle of the Phase 8 forced CoT benchmark.")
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

    print(f"  Cycle {args.cycle_num}: Starting [Phase 8: Forced CoT Strategy]...", flush=True)

    steps = []
    final_status = "CYCLE_ERROR"
    output_path = "error.log"
    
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
            print(f"    Cycle {args.cycle_num}: Validating generated code...", flush=True)
            validation_result = run_test_validation(clean_output, "01_TestDefinitions/alternating_subsequence_processor/test_runner.py", args.python_exec)
            step_1_data["validation"] = validation_result
            
            if validation_result["passed"]:
                validation_passed = True
                print(f"    Cycle {args.cycle_num}: Validation PASSED.", flush=True)
            else:
                print(f"    Cycle {args.cycle_num}: Validation FAILED. Attempting forced CoT self-correction...", flush=True)
                full_error_output = f"{validation_result['output']}\n{validation_result['error']}"
                
                # Extract semantic feedback for the analysis prompt
                test_input_match = re.search(r"__FAILED_TEST_INPUT__:(.*)", full_error_output)
                expected_output_match = re.search(r"__FAILED_TEST_EXPECTED__:(.*)", full_error_output)
                actual_output_match = re.search(r"__FAILED_TEST_ACTUAL__:(.*)", full_error_output)
                failed_test_input = test_input_match.group(1).strip() if test_input_match else "N/A"
                expected_output = expected_output_match.group(1).strip() if expected_output_match else "N/A"
                actual_output = actual_output_match.group(1).strip() if actual_output_match else "N/A"

                # --- STEP 1: Get Analysis ---
                analysis_prompt_template = pathlib.Path("02_Prompts/analyze_only_phase8.prompt").read_text()
                analysis_prompt = analysis_prompt_template.replace('__FAILED_TEST_INPUT__', failed_test_input)
                analysis_prompt = analysis_prompt.replace('__FAILED_TEST_EXPECTED__', expected_output)
                analysis_prompt = analysis_prompt.replace('__FAILED_TEST_ACTUAL__', actual_output)
                analysis_prompt = analysis_prompt.replace('__PYTEST_ERROR__', full_error_output)

                analysis_raw_response = call_llm_api(analysis_prompt, args.model, args.api_url, attempt_type="analysis_1")
                
                # Check if analysis is valid structured text, not code or refusal
                analysis_is_valid_structure = validate_analysis_structure(analysis_raw_response)
                
                analysis_step_data = {"step_name": "get_analysis_1", "prompt": analysis_prompt, "raw_response": analysis_raw_response, "clean_output": analysis_raw_response if analysis_is_valid_structure else "INVALID_ANALYSIS_FORMAT"}
                steps.append(analysis_step_data)

                final_analysis_text = ""
                if analysis_is_valid_structure:
                    final_analysis_text = analysis_raw_response
                    print(f"    Cycle {args.cycle_num}: Analysis 1 successful.", flush=True)
                else:
                    print(f"    Cycle {args.cycle_num}: Analysis 1 failed validation. Attempting silent retry for analysis...", flush=True)
                    # --- SILENT RETRY FOR ANALYSIS ---
                    retry_analysis_raw_response = call_llm_api(analysis_prompt, args.model, args.api_url, attempt_type="analysis_retry")
                    analysis_is_valid_structure_retry = validate_analysis_structure(retry_analysis_raw_response)

                    retry_analysis_step_data = {"step_name": "get_analysis_2_RETRY", "prompt": analysis_prompt, "raw_response": retry_analysis_raw_response, "clean_output": retry_analysis_raw_response if analysis_is_valid_structure_retry else "INVALID_ANALYSIS_FORMAT_RETRY"}
                    steps.append(retry_analysis_step_data)

                    if analysis_is_valid_structure_retry:
                        final_analysis_text = retry_analysis_raw_response
                        print(f"    Cycle {args.cycle_num}: Analysis retry successful.", flush=True)
                    else:
                        print(f"    Cycle {args.cycle_num}: Analysis retry failed. Cannot proceed with code generation.", flush=True)
                
                # --- STEP 2: Get Code from Analysis ---
                healed_code = ""
                if final_analysis_text: # Only proceed if we have valid analysis
                    code_gen_prompt_template = pathlib.Path("02_Prompts/code_from_analysis_phase8.prompt").read_text()
                    code_gen_prompt = code_gen_prompt_template.replace('__MODEL_ANALYSIS_TEXT__', final_analysis_text)
                    code_gen_prompt = code_gen_prompt.replace('__ORIGINAL_SIGMALISP_SPEC__', input_content) # Use original Sigma-Lisp input

                    healed_raw_response = call_llm_api(code_gen_prompt, args.model, args.api_url, attempt_type="codegen_1")
                    healed_code = parse_llm_response(healed_raw_response, language="python")
                    
                    code_gen_step_data = {"step_name": "get_code_from_analysis_1", "prompt": code_gen_prompt, "raw_response": healed_raw_response, "clean_output": healed_code}
                    steps.append(code_gen_step_data)

                    print(f"    Cycle {args.cycle_num}: Re-validating generated code from analysis (1st attempt)...", flush=True)
                    healed_validation_result = run_test_validation(healed_code, "01_TestDefinitions/alternating_subsequence_processor/test_runner.py", args.python_exec)
                    code_gen_step_data["validation"] = healed_validation_result

                    if healed_validation_result["passed"]:
                        validation_passed = True
                        clean_output = healed_code
                        print(f"    Cycle {args.cycle_num}: Code generation from analysis SUCCESSFUL (1st attempt).", flush=True)
                    else:
                        print(f"    Cycle {args.cycle_num}: Code generation from analysis FAILED (1st attempt). Attempting silent retry for code generation...", flush=True)
                        # --- SILENT RETRY FOR CODE GENERATION ---
                        retry_code_raw_response = call_llm_api(code_gen_prompt, args.model, args.api_url, attempt_type="codegen_retry")
                        retry_healed_code = parse_llm_response(retry_code_raw_response, language="python")

                        retry_codegen_step_data = {"step_name": "get_code_from_analysis_2_RETRY", "prompt": code_gen_prompt, "raw_response": retry_code_raw_response, "clean_output": retry_healed_code}
                        steps.append(retry_codegen_step_data)

                        print(f"    Cycle {args.cycle_num}: Re-validating generated code from analysis (2nd attempt)...", flush=True)
                        retry_validation_result = run_test_validation(retry_healed_code, "01_TestDefinitions/alternating_subsequence_processor/test_runner.py", args.python_exec)
                        retry_codegen_step_data["validation"] = retry_validation_result

                        if retry_validation_result["passed"]:
                            validation_passed = True
                            clean_output = retry_healed_code
                            print(f"    Cycle {args.cycle_num}: Code generation from analysis SUCCESSFUL (2nd attempt).", flush=True)
                        else:
                            print(f"    Cycle {args.cycle_num}: Code generation from analysis FAILED (2nd attempt).", flush=True)
                
        else: # code_to_spec direction - no Python validation needed here
            validation_passed = True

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
