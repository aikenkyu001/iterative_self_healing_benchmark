import json
import sys

try:
    from solution import permute_unique
except ImportError:
    def permute_unique(nums):
        print("FAILURE: Function 'permute_unique' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "Basic with duplicates",
            "nums": [1, 1, 2],
            "expected": [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
        },
        {
            "name": "No duplicates",
            "nums": [1, 2, 3],
            "expected": [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
        },
        {
            "name": "All duplicates",
            "nums": [1, 1, 1],
            "expected": [[1, 1, 1]]
        },
        {
            "name": "Empty list",
            "nums": [],
            "expected": [[]]
        },
        {
            "name": "Single element",
            "nums": [5],
            "expected": [[5]]
        },
        {
            "name": "More complex duplicates",
            "nums": [2, 2, 1, 1],
            "expected": [
                [1,1,2,2], [1,2,1,2], [1,2,2,1],
                [2,1,1,2], [2,1,2,1], [2,2,1,1]
            ]
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            actual_json = permute_unique(test["nums"])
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

            
            # Sort the inner lists for consistent comparison, then sort the outer list
            sorted_actual = sorted([sorted(p) for p in actual_result])
            sorted_expected = sorted([sorted(p) for p in test["expected"]])

            if sorted_actual == sorted_expected:
                pass
            else:
                all_passed = False
                print("FAILURE")
                print(f"__FAILED_TEST_INPUT__:nums={test['nums']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:nums={test['nums']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
