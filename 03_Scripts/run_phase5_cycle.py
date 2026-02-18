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
    """
    Parses the LLM's markdown response to extract the code block.
    More robust to extra markdown headers like ```markdown\n```\n.
    """
    try:
        # Try to find the specific language block first
        start_marker = f"```{language}"
        start_index = response_text.find(start_marker)

        # If not found, try generic code block
        if start_index == -1:
            start_marker = "```"
            start_index = response_text.find(start_marker)
        
        # If still not found, return raw text
        if start_index == -1:
            return response_text

        # Find the end of the code block after the start marker
        end_marker = "```"
        # Search for the end_marker starting *after* the start_marker itself.
        # Add len(start_marker) to ensure we don't match the start_marker again.
        end_index = response_text.find(end_marker, start_index + len(start_marker))
        
        # If end marker not found, assume it's the rest of the string
        if end_index == -1:
            return response_text[start_index + len(start_marker):].strip()

        # Extract the content between markers
        return response_text[start_index + len(start_marker):end_index].strip()
    except Exception:
        return response_text # Return the raw text on any parsing error

def run_test_validation(code_to_test, test_runner_path, python_exec):
    with open(test_runner_path, "r") as f:
        test_runner_content = f.read()
    full_script_content = code_to_test + "\n\n" + test_runner_content
    temp_script_path = pathlib.Path.cwd() / "temp_test_run.py"
    with open(temp_script_path, "w") as f:
        f.write(full_script_content)
    try:
        process = subprocess.run([python_exec, str(temp_script_path)], capture_output=True, text=True, timeout=30)
        if "SUCCESS" in process.stdout:
            return {"passed": True, "output": process.stdout, "error": process.stderr}
        else:
            return {"passed": False, "output": process.stdout, "error": process.stderr}
    finally:
        if os.path.exists(temp_script_path):
            os.remove(temp_script_path)

def main():
    parser = argparse.ArgumentParser(description="Run a single cycle of the Phase 4 guided commenting benchmark.")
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

    print(f"  Cycle {args.cycle_num}: Starting [Phase 5: Reduced Prompt Load]...", flush=True)

    steps = []
    final_status = "CYCLE_ERROR"
    output_path = "error.log"
    
    try:
        input_path = pathlib.Path(args.input_file)
        input_content = input_path.read_text()
        
        # Determine prompt paths based on cycle_num
        if args.cycle_num == 1:
            code_to_spec_prompt_name = "code_with_comments_to_sigma_lisp.prompt"
            spec_to_code_prompt_name = "spec_to_commented_code.prompt"
            debug_prompt_name = "debug_code.prompt" # Fallback, not used if semantic is active
            debug_semantic_prompt_name = "debug_code_semantic.prompt"
        else:
            code_to_spec_prompt_name = "code_with_comments_to_sigma_lisp_short.prompt"
            spec_to_code_prompt_name = "spec_to_commented_code_short.prompt"
            debug_prompt_name = "debug_code.prompt" # Fallback, not used if semantic is active
            debug_semantic_prompt_name = "debug_code_semantic_short.prompt"

        if input_path.suffix == '.py':
            direction = "code_to_spec"
            prompt_template_path = pathlib.Path(f"02_Prompts/{code_to_spec_prompt_name}")
            output_extension = ".sigmalisp"
            response_lang = "lisp"
        else: # .sigmalisp
            direction = "spec_to_code"
            prompt_template_path = pathlib.Path(f"02_Prompts/{spec_to_code_prompt_name}")
            output_extension = ".py"
            response_lang = "python"
        
        prompt_template = pathlib.Path(prompt_template_path).read_text()
        prompt = prompt_template.replace('{code_block}', input_content)
        
        raw_response = call_llm_api(prompt, args.model, args.api_url)
        clean_output = parse_llm_response(raw_response, language=response_lang)
        
        step_1_data = {
            "step_name": direction,
            "prompt": prompt,
            "raw_response": raw_response,
            "clean_output": clean_output
        }
        steps.append(step_1_data)

        validation_passed = False
        if direction == "spec_to_code":
            print(f"    Cycle {args.cycle_num}: Validating generated code...", flush=True)
            validation_result = run_test_validation(clean_output, "01_TestDefinitions/alternating_subsequence_processor/test_runner.py", args.python_exec)
            step_1_data["validation"] = validation_result
            
            if validation_result["passed"]:
                print(f"    Cycle {args.cycle_num}: Validation PASSED.", flush=True)
                validation_passed = True
            else:
                print(f"    Cycle {args.cycle_num}: Validation FAILED.", flush=True)
                # --- Phase 5: Semantic Self-Healing Logic (using short debug prompt for cycle > 1) ---
                print(f"    Cycle {args.cycle_num}: Attempting SEMANTIC self-healing...", flush=True)
                
                full_error_output = f"{validation_result['output']}\n{validation_result['error']}"
                test_input_match = re.search(r"__FAILED_TEST_INPUT__:(.*)", full_error_output)
                expected_output_match = re.search(r"__FAILED_TEST_EXPECTED__:(.*)", full_error_output)
                actual_output_match = re.search(r"__FAILED_TEST_ACTUAL__:(.*)", full_error_output)

                if not (test_input_match and expected_output_match and actual_output_match):
                    print("    Could not parse semantic feedback. Falling back to generic error message.", flush=True)
                    debug_prompt_template = pathlib.Path("02_Prompts/debug_code.prompt").read_text() # Default to long debug prompt if parsing fails
                    debug_prompt = debug_prompt_template.format(
                        specification=input_content,
                        failed_code=clean_output,
                        error_message=full_error_output
                    )
                else:
                    debug_prompt_template = pathlib.Path(f"02_Prompts/{debug_semantic_prompt_name}").read_text()
                    debug_prompt = debug_prompt_template.format(
                        specification=input_content,
                        failed_code=clean_output,
                        test_input=test_input_match.group(1),
                        expected_output=expected_output_match.group(1),
                        actual_output=actual_output_match.group(1)
                    )
                    
                debug_raw_response = call_llm_api(debug_prompt, args.model, args.api_url)
                healed_code = parse_llm_response(debug_raw_response, language="python")
                
                heal_step_data = {
                    "step_name": "semantic_self_healing",
                    "prompt": debug_prompt,
                    "raw_response": debug_raw_response,
                    "clean_output": healed_code
                }
                steps.append(heal_step_data)

                print(f"    Cycle {args.cycle_num}: Re-validating healed code...", flush=True)
                healed_validation_result = run_test_validation(
                    healed_code,
                    "01_TestDefinitions/alternating_subsequence_processor/test_runner_semantic.py",
                    args.python_exec
                )
                heal_step_data["validation"] = healed_validation_result

                if healed_validation_result["passed"]:
                    print(f"    Cycle {args.cycle_num}: Semantic self-healing SUCCESSFUL.", flush=True)
                    validation_passed = True
                    clean_output = healed_code
                else:
                    print(f"    Cycle {args.cycle_num}: Semantic self-healing FAILED.", flush=True)
                
        else: # code_to_spec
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