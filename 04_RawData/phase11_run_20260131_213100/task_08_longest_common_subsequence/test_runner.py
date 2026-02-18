import json
import sys

try:
    from solution import longest_common_subsequence
except ImportError:
    def longest_common_subsequence(text1, text2):
        print("FAILURE: Function 'longest_common_subsequence' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "Basic LCS",
            "text1": "abcde",
            "text2": "ace",
            "expected": 3
        },
        {
            "name": "Full match",
            "text1": "abc",
            "text2": "abc",
            "expected": 3
        },
        {
            "name": "No common subsequence",
            "text1": "abc",
            "text2": "def",
            "expected": 0
        },
        {
            "name": "Empty string 1",
            "text1": "",
            "text2": "abc",
            "expected": 0
        },
        {
            "name": "Empty string 2",
            "text1": "abc",
            "text2": "",
            "expected": 0
        },
        {
            "name": "Longer common subsequence",
            "text1": "AGGTAB",
            "text2": "GXTXAYB",
            "expected": 4 # GTAB
        },
        {
            "name": "One character difference",
            "text1": "banana",
            "text2": "bandana",
            "expected": 6 # banana
        },
        {
            "name": "Mixed case (assuming case-sensitive)",
            "text1": "ABC",
            "text2": "abc",
            "expected": 0
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            actual_json = longest_common_subsequence(test["text1"], test["text2"])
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
                print("FAILURE")
                print(f"__FAILED_TEST_INPUT__:text1='{test['text1']}', text2='{test['text2']}'")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:text1='{test['text1']}', text2='{test['text2']}'")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
