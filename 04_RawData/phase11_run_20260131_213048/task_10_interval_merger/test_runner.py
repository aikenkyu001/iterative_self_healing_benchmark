import json
import sys

try:
    from solution import merge_intervals
except ImportError:
    def merge_intervals(intervals):
        print("FAILURE: Function 'merge_intervals' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "Basic Overlap",
            "intervals": [[1,3],[2,6],[8,10],[15,18]],
            "expected": [[1,6],[8,10],[15,18]]
        },
        {
            "name": "Adjacent Intervals",
            "intervals": [[1,4],[4,5]],
            "expected": [[1,5]]
        },
        {
            "name": "Contained Intervals",
            "intervals": [[1,4],[2,3]],
            "expected": [[1,4]]
        },
        {
            "name": "No Overlap",
            "intervals": [[1,2],[3,4],[5,6]],
            "expected": [[1,2],[3,4],[5,6]]
        },
        {
            "name": "Full Overlap",
            "intervals": [[1,10],[2,3],[4,5]],
            "expected": [[1,10]]
        },
        {
            "name": "Empty List",
            "intervals": [],
            "expected": []
        },
        {
            "name": "Single Interval",
            "intervals": [[1,5]],
            "expected": [[1,5]]
        },
        {
            "name": "Unsorted Intervals (should be sorted by solution)",
            "intervals": [[8,10],[1,3],[15,18],[2,6]],
            "expected": [[1,6],[8,10],[15,18]] # Solution will sort this
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            actual_json = merge_intervals(test["intervals"])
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
                print(f"__FAILED_TEST_INPUT__:intervals={test['intervals']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:intervals={test['intervals']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
