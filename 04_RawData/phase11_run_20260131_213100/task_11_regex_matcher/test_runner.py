import json
import sys

try:
    from solution import is_match
except ImportError:
    def is_match(text, pattern):
        print("FAILURE: Function 'is_match' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {"name": "Pattern: a, Text: aa", "text": "aa", "pattern": "a", "expected": False},
        {"name": "Pattern: a*, Text: aa", "text": "aa", "pattern": "a*", "expected": True},
        {"name": "Pattern: .*, Text: ab", "text": "ab", "pattern": ".*", "expected": True},
        {"name": "Pattern: c*a*b, Text: aab", "text": "aab", "pattern": "c*a*b", "expected": True},
        {"name": "Pattern: mis*is*p*i*, Text: mississippi", "text": "mississippi", "pattern": "mis*is*p*i*", "expected": False},
        {"name": "Pattern: a*b, Text: cb", "text": "cb", "pattern": "a*b", "expected": False},
        {"name": "Pattern: a., Text: ab", "text": "ab", "pattern": "a.", "expected": True},
        {"name": "Pattern: .*, Text: ", "text": "", "pattern": ".*", "expected": True},
        {"name": "Pattern: a, Text: ", "text": "", "pattern": "a", "expected": False},
        {"name": "Pattern: *, Text: a", "text": "a", "pattern": "*", "expected": False}, # Invalid pattern, but LLM might handle
        {"name": "Pattern: c*b, Text: b", "text": "b", "pattern": "c*b", "expected": True},
        {"name": "Pattern: a*b.c*, Text: abxac", "text": "abxac", "pattern": "a*b.c*", "expected": False},
        {"name": "Pattern: a*a, Text: a", "text": "a", "pattern": "a*a", "expected": True},
        {"name": "Pattern: b*, Text: a", "text": "a", "pattern": "b*", "expected": False}
    ]

    all_passed = True
    for test in test_cases:
        try:
            actual_json = is_match(test["text"], test["pattern"])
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
                print(f"__FAILED_TEST_INPUT__:text='{test['text']}', pattern='{test['pattern']}'")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:text='{test['text']}', pattern='{test['pattern']}'")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
