import json
import sys
import random

try:
    from solution import find_kth_largest
except ImportError:
    def find_kth_largest(nums, k):
        print("FAILURE: Function 'find_kth_largest' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "Basic test 1",
            "nums": [3, 2, 1, 5, 6, 4],
            "k": 2,
            "expected": 5
        },
        {
            "name": "Basic test 2",
            "nums": [3, 2, 3, 1, 2, 4, 5, 5, 6],
            "k": 4,
            "expected": 4
        },
        {
            "name": "Single element array",
            "nums": [1],
            "k": 1,
            "expected": 1
        },
        {
            "name": "All elements same",
            "nums": [7, 7, 7, 7],
            "k": 3,
            "expected": 7
        },
        {
            "name": "Negative numbers",
            "nums": [-1, -5, -2, -8, -3],
            "k": 2,
            "expected": -2
        },
        {
            "name": "Large array, k=1",
            "nums": list(range(1000)),
            "k": 1,
            "expected": 999
        },
        {
            "name": "Large array, k=large",
            "nums": list(range(1000)),
            "k": 500,
            "expected": 500
        },
        {
            "name": "Unsorted large array",
            "nums": [random.randint(0, 1000) for _ in range(200)],
            "k": 10,
            "expected": sorted([random.randint(0, 1000) for _ in range(200)], reverse=True)[9]
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            # Need to re-sort for the random test case to get the expected value correctly at runtime
            if "Unsorted large array" in test["name"]:
                test["expected"] = sorted(test["nums"], reverse=True)[test["k"] - 1]

            actual_json = find_kth_largest(test["nums"], test["k"])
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
                print(f"__FAILED_TEST_INPUT__:nums={test['nums']}, k={test['k']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:nums={test['nums']}, k={test['k']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
