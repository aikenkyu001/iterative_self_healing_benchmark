import sys
import json

try:
    from solution import min_window
except ImportError:
    def min_window(s, t):
        print("FAILURE: Function 'min_window' not found.", file=sys.stderr)
        return json.dumps("") # Default to empty string

def run_tests():
    test_cases = [
        {
            "name": "Basic Example",
            "s": "ADOBECODEBANC", "t": "ABC", "expected": "BANC"
        },
        {
            "name": "No Window Found",
            "s": "a", "t": "aa", "expected": ""
        },
        {
            "name": "Single Character",
            "s": "a", "t": "a", "expected": "a"
        },
        {
            "name": "Target with Duplicates",
            "s": "AA", "t": "AA", "expected": "AA"
        },
        {
            "name": "Complex Example 1",
            "s": "a", "t": "a", "expected": "a"
        },
        {
            "name": "Complex Example 2",
            "s": "b", "t": "b", "expected": "b"
        },
        {
            "name": "Complex Example 3",
            "s": "cabwefgewcwaefgcf", "t": "cae", "expected": "cwae"
        }
    ]

    all_passed = True
    for test in test_cases:
        sys.stdout.write(f"Running test: {test['name']}\n")
        try:
            actual_json = min_window(test["s"], test["t"])
            _llm_raw_output_ = actual_json

            actual_result = None

            if isinstance(_llm_raw_output_, (int, float, bool)): # Direct number/boolean

                actual_result = _llm_raw_output_

            elif isinstance(_llm_raw_output_, str):

                try:

                    actual_result = json.loads(_llm_raw_output_)

                except json.JSONDecodeError:

                    actual_result = _llm_raw_output_  # Treat as raw string if JSON parsing fails

            else:

                actual_result = _llm_raw_output_  # For other types (list, dict, None), assume direct comparison is intended

            
            if actual_result == test["expected"]:
                pass
            else:
                all_passed = False
                sys.stdout.write(f"FAILURE: Test '{test['name']}' failed.\n")
                sys.stdout.write(f"__FAILED_TEST_INPUT__:s='{test['s']}', t='{test['t']}'\n")
                sys.stdout.write(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}\n")
                sys.stdout.write(f"__FAILED_TEST_ACTUAL__:{actual_json}\n")
                break
        except Exception as e:
            all_passed = False
            sys.stdout.write(f"FAILURE: Test '{test['name']}' caused an exception: {e}\n")
            sys.stdout.write(f"__FAILED_TEST_INPUT__:s='{test['s']}', t='{test['t']}'\n")
            sys.stdout.write(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}\n")
            break
    
    if all_passed:
        sys.stdout.write("SUCCESS\n")
    else:
        sys.stdout.write("FAILURE\n")

if __name__ == "__main__":
    run_tests()
