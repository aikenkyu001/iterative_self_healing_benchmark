import sys
import json

try:
    from solution import regex_match
except ImportError:
    def regex_match(s, p):
        print("FAILURE: Function 'regex_match' not found.", file=sys.stderr)
        return json.dumps(False) # Default to False

def run_tests():
    test_cases = [
        {
            "name": "Basic Match",
            "s": "aa", "p": "a", "expected": False
        },
        {
            "name": "Exact Match",
            "s": "aa", "p": "aa", "expected": True
        },
        {
            "name": "Dot Operator",
            "s": "ab", "p": "a.", "expected": True
        },
        {
            "name": "Star Operator (zero occurrences)",
            "s": "aa", "p": "a*", "expected": True
        },
        {
            "name": "Star Operator (multiple occurrences)",
            "s": "aaa", "p": "a*", "expected": True
        },
        {
            "name": "Star Operator (one occurrence)",
            "s": "a", "p": "a*", "expected": True
        },
        {
            "name": "Star with Dot",
            "s": "ab", "p": ".*", "expected": True
        },
        {
            "name": "Star with Dot (empty string)",
            "s": "", "p": ".*", "expected": True
        },
        {
            "name": "Star with Dot (no match)",
            "s": "a", "p": "ab*", "expected": True
        },
        {
            "name": "Complex Pattern 1",
            "s": "aab", "p": "c*a*b", "expected": True
        },
        {
            "name": "Complex Pattern 2",
            "s": "mississippi", "p": "mis*is*p*.", "expected": False
        },
        {
            "name": "Complex Pattern 3",
            "s": "ab", "p": ".*c", "expected": False
        },
        {
            "name": "Empty String, Empty Pattern",
            "s": "", "p": "", "expected": True
        },
        {
            "name": "Empty String, Non-empty Pattern",
            "s": "", "p": "a", "expected": False
        }
    ]

    all_passed = True
    for test in test_cases:
        sys.stdout.write(f"Running test: {test['name']}\n")
        try:
            actual_json = regex_match(test["s"], test["p"])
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
                sys.stdout.write(f"__FAILED_TEST_INPUT__:s='{test['s']}', p='{test['p']}'\n")
                sys.stdout.write(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}\n")
                sys.stdout.write(f"__FAILED_TEST_ACTUAL__:{actual_json}\n")
                break
        except Exception as e:
            all_passed = False
            sys.stdout.write(f"FAILURE: Test '{test['name']}' caused an exception: {e}\n")
            sys.stdout.write(f"__FAILED_TEST_INPUT__:s='{test['s']}', p='{test['p']}'\n")
            sys.stdout.write(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}\n")
            break
    
    if all_passed:
        sys.stdout.write("SUCCESS\n")
    else:
        sys.stdout.write("FAILURE\n")

if __name__ == "__main__":
    run_tests()
