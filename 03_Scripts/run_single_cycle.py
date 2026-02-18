import argparse
import json
import os
import subprocess
import pathlib
import datetime
import requests


# This script is a placeholder for the core logic of a single experimental cycle.
# A real implementation would require a function to call an LLM API.


import requests

def call_llm_api(prompt, model_name, api_url):
    """
    Calls the Ollama API to get a response from the specified model.
    """
    print(f"--- Calling Ollama API for model {model_name} ---", flush=True)
    try:
        payload = {
            "model": model_name,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.0,
                "seed": 42
            }
        }
        
        response = requests.post(
            f"{api_url}/api/generate",
            json=payload,
            timeout=300  # 5-minute timeout
        )
        response.raise_for_status()  # Raise an exception for bad status codes
        
        response_json = response.json()
        return response_json.get("response", "")

    except requests.exceptions.RequestException as e:
        print(f"!!! API Call Error: {e}", flush=True)
        return f"API_ERROR: {e}"
    except json.JSONDecodeError as e:
        print(f"!!! API JSON Decode Error: {e}", flush=True)
        return f"JSON_DECODE_ERROR: {e}"




def parse_llm_response(response_text, language="python"):
    """
    Parses the LLM's markdown response to extract the code block.
    """
    try:
        # Find the start of the code block
        start_marker = f"```{language}"
        start_index = response_text.find(start_marker)
        if start_index == -1:
            # Fallback for just ```
            start_marker = "```"
            start_index = response_text.find(start_marker)
            if start_index == -1:
                return response_text # Assume raw code was returned

        # Find the end of the code block
        end_marker = "```"
        end_index = response_text.find(end_marker, start_index + len(start_marker))
        if end_index == -1:
            return response_text[start_index + len(start_marker):]

        return response_text[start_index + len(start_marker):end_index].strip()
    except Exception:
        return response_text # Return the raw text on any parsing error

def run_test_validation(code_to_test, test_runner_path, python_exec):
    """
    Runs the generated code against the test_runner.py script by combining them
    into a single executable script.
    """
    temp_script_path = pathlib.Path.cwd() / "temp_test_run.py"

    try:
        # Read the test runner's content
        test_runner_content = pathlib.Path(test_runner_path).read_text()

        # Combine the generated code and the test runner code into a single script.
        # The generated code comes first, so its functions are defined before the
        # test runner code tries to call them.
        combined_script_content = f"{code_to_test}\n\n# --- Appended Test Runner ---\n\n{test_runner_content}"

        # Write the combined script to a temporary file
        with open(temp_script_path, "w", encoding="utf-8") as f:
            f.write(combined_script_content)

        # Execute the combined script
        process = subprocess.run(
            [python_exec, str(temp_script_path)],
            capture_output=True,
            text=True,
            timeout=30,
            encoding="utf-8"
        )
        stdout = process.stdout
        stderr = process.stderr

        if "SUCCESS" in stdout:
            return {"passed": True, "output": stdout}
        else:
            return {"passed": False, "output": stdout, "error": stderr}
    finally:
        # Clean up the temporary file
        if temp_script_path.exists():
            os.remove(temp_script_path)


def main():
    parser = argparse.ArgumentParser(description="Run a single cycle of the iterative self-healing benchmark.")
    parser.add_argument("--model", required=True, help="Name of the LLM to use.")
    parser.add_argument("--phase", required=True, type=int, choices=[1, 2, 3], help="Experiment phase (1, 2, or 3).")
    parser.add_argument("--cycle-num", required=True, type=int, help="Current cycle number (1-10).")
    parser.add_argument("--run-id", required=True, help="Unique ID for this experimental run.")
    parser.add_argument("--input-file", required=True, help="Path to the input file (either .py or .sigmalisp).")
    parser.add_argument("--output-dir", required=True, help="Directory to save results and artifacts.")
    parser.add_argument("--python-exec", default="python3", help="Path to the python executable for validation.")
    # In a real scenario, the API URL would be an argument or environment variable
    parser.add_argument("--api-url", default="http://192.168.3.213:11434", help="Ollama API URL.")
    parser.add_argument("--task-dir", required=False, help="Directory containing the task's test_runner.py and spec.")
    
    args = parser.parse_args()
    
    # task_dirが明示的に指定されていない場合、input_fileから推測する
    if not args.task_dir:
        input_path_obj = pathlib.Path(args.input_file)
        # input_fileの親ディレクトリをtask_dirとする
        args.task_dir = str(input_path_obj.parent)

    output_dir = pathlib.Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Initialize output_path before the try block
    output_path = None 

    print(f"  Cycle {args.cycle_num}: Starting...", flush=True)

    steps = []
    
    try:
        # 1. Determine direction and load prompt
        input_path = pathlib.Path(args.input_file)
        input_content = input_path.read_text()
        
        if input_path.suffix == '.py':
            direction = "code_to_spec"
            prompt_template_path = pathlib.Path("02_Prompts/code_to_sigma_lisp.prompt")
            output_extension = ".sigmalisp"
            response_lang = "lisp"
        else: # .sigmalisp
            direction = "spec_to_code"
            if args.phase == 3:
                prompt_template_path = pathlib.Path("02_Prompts/spec_to_commented_code.prompt")
            else: # Phases 1 and 2
                prompt_template_path = pathlib.Path("02_Prompts/spec_to_code_conceptual.prompt")
            output_extension = ".py"
            response_lang = "python"
        
        prompt_template = prompt_template_path.read_text()
        prompt = prompt_template.replace('{code_block}', input_content)
        
        # 2. Call LLM
        raw_response = call_llm_api(prompt, args.model, args.api_url)
        
        # 3. Parse response and apply normalizations
        clean_output = parse_llm_response(raw_response, language=response_lang)
        
        # Apply normalizations
        # try:
        #     from normalize_code import apply_all_normalizations
        #     normalized_code = apply_all_normalizations(clean_output)
        #     if normalized_code != clean_output:
        #         print(f"    Cycle {args.cycle_num}: Code normalized.", flush=True)
        #         clean_output = normalized_code
        # except ImportError:
        #     print("!!! Normalizer script not found. Skipping normalization.", flush=True)
        # except Exception as e:
        #     print(f"!!! Error during normalization: {e}. Skipping normalization.", flush=True)

        step_1_data = {
            "step_name": direction,
            "prompt": prompt,
            "raw_response": raw_response,
            "clean_output": clean_output,
            # "normalized_code": normalized_code # Add normalized code to results
        }
        steps.append(step_1_data)

        # 4. Validation and Self-Healing
        validation_passed = False
        if direction == "spec_to_code":
            print(f"    Cycle {args.cycle_num}: Validating generated code...", flush=True)
            validation_result = run_test_validation(
                clean_output,
                f"{args.task_dir}/test_runner.py",
                args.python_exec
            )
            step_1_data["validation"] = validation_result
            
            if validation_result["passed"]:
                print(f"    Cycle {args.cycle_num}: Validation PASSED.", flush=True)
                validation_passed = True
            else:
                print(f"    Cycle {args.cycle_num}: Validation FAILED.", flush=True)
                # --- Self-Healing Logic ---
                if args.phase in [2, 3]:
                    print(f"    Cycle {args.cycle_num}: Attempting self-healing (Phase {args.phase})...", flush=True)
                    
                    # Try to parse the detailed test failure to create a better prompt
                    first_failing_case = None
                    try:
                        # The output from the test runner is expected to be a JSON string
                        test_results = json.loads(validation_result['output'])
                        if isinstance(test_results, list):
                            for case in test_results:
                                if not case.get('passed', True):
                                    first_failing_case = case
                                    break
                    except (json.JSONDecodeError, IndexError):
                        first_failing_case = None # Could not parse, will use simpler prompt
                    
                    if first_failing_case:
                        debug_prompt_template = pathlib.Path("02_Prompts/debug_code_semantic.prompt").read_text()
                        debug_prompt = debug_prompt_template.format(
                            specification=input_content,
                            failed_code=clean_output,
                            test_input=json.dumps(first_failing_case.get('input'), indent=4),
                            expected_output=json.dumps(first_failing_case.get('expected'), indent=4),
                            actual_output=json.dumps(first_failing_case.get('actual'), indent=4)
                        )
                    else:
                        # Fallback to a simpler prompt if detailed test case parsing fails
                        debug_prompt_template = pathlib.Path("02_Prompts/debug_code_semantic_short.prompt").read_text()
                        debug_prompt = debug_prompt_template.format(
                            specification=input_content,
                            failed_code=clean_output,
                            error_message=f"{validation_result['output']}\n{validation_result['error']}"
                        )
                        
                    debug_raw_response = call_llm_api(debug_prompt, args.model, args.api_url)
                    healed_code = parse_llm_response(debug_raw_response, language="python")
                    
                    heal_step_data = {
                        "step_name": "self_healing",
                        "prompt": debug_prompt,
                        "raw_response": debug_raw_response,
                        "clean_output": healed_code
                    }
                    steps.append(heal_step_data)

                    print(f"    Cycle {args.cycle_num}: Re-validating healed code...", flush=True)
                    healed_validation_result = run_test_validation(
                        healed_code,
                        f"{args.task_dir}/test_runner.py",
                        args.python_exec
                    )
                    heal_step_data["validation"] = healed_validation_result

                    if healed_validation_result["passed"]:
                        print(f"    Cycle {args.cycle_num}: Self-healing SUCCESSFUL.", flush=True)
                        validation_passed = True
                        clean_output = healed_code # Use the healed code for the next step
                    else:
                        print(f"    Cycle {args.cycle_num}: Self-healing FAILED.", flush=True)
                        # Stop the run
                else: # Phase 1
                    print(f"    Cycle {args.cycle_num}: Not attempting self-healing (Phase 1).", flush=True)
        else: # code_to_spec
            # No validation for spec, always treated as "passed" for the cycle to continue
            validation_passed = True

        # 5. Save output for next cycle and final results
        output_filename = f"cycle_{args.cycle_num}_output{output_extension}"
        output_path = output_dir / output_filename
        output_path.write_text(clean_output)

        final_status = "CYCLE_SUCCESS" if validation_passed else "CYCLE_FAILURE"

    except Exception as e:
        print(f"  Cycle {args.cycle_num}: An unexpected error occurred: {e}", flush=True)
        final_status = "CYCLE_ERROR"
        steps.append({"error": str(e)})

    result_data = {
        "args": vars(args),
        "timestamp": datetime.datetime.now().isoformat(),
        "status": final_status,
        "steps": steps
    }
    result_path = output_dir / f"cycle_{args.cycle_num}_result.json"
    result_path.write_text(json.dumps(result_data, indent=4))
    
    # This output is crucial for the orchestrator script to know the next input file and status
    print(f"__STATUS__{final_status}", flush=True)
    print(f"__NEXT_INPUT__{output_path}", flush=True)

    print(f"  Cycle {args.cycle_num}: Finished with status {final_status}.", flush=True)


if __name__ == "__main__":
    main()