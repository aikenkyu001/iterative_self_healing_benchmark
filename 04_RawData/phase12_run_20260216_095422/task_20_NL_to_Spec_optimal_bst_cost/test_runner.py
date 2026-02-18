import json
import sys

try:
    from solution import optimal_bst_cost
except ImportError:
    def optimal_bst_cost(keys, frequencies):
        print("FAILURE: Function 'optimal_bst_cost' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "GeeksforGeeks Example 1",
            "keys": [10, 12, 20],
            "frequencies": [34, 8, 50],
            "expected": 142
        },
        {
            "name": "Single Key",
            "keys": [10],
            "frequencies": [50],
            "expected": 50
        },
        {
            "name": "Two Keys",
            "keys": [10, 20],
            "frequencies": [10, 20],
            "expected": 40 # Root 20: 20*1 + 10*2 = 40. Root 10: 10*1 + 20*2 = 50. Optimal is 40.
        },
        {
            "name": "More Keys, varied frequencies",
            "keys": [10, 20, 30, 40],
            "frequencies": [4, 2, 6, 3],
            "expected": 26 # Calculated manually or via reference solution
        },
        {
            "name": "Keys with zero frequency",
            "keys": [1, 2, 3],
            "frequencies": [0, 10, 0],
            "expected": 10 # Optimal is 10.
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            num_frequencies = len(test["frequencies"])
            dummy_frequencies = [0.0] * (num_frequencies + 1) # Generate dummy_freq as list of zeros
            actual_json = optimal_bst_cost(test["keys"], test["frequencies"], dummy_frequencies)
            _llm_raw_output_ = actual_json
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

            
            if actual_result == test["expected"]:
                pass
            else:
                all_passed = False
                print("FAILURE")
                print(f"__FAILED_TEST_INPUT__:keys={test['keys']}, frequencies={test['frequencies']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:keys={test['keys']}, frequencies={test['frequencies']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
