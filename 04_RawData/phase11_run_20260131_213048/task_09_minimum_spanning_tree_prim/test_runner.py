import json
import sys

try:
    from solution import prim_mst
except ImportError:
    def prim_mst(graph):
        print("FAILURE: Function 'prim_mst' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "Basic Connected Graph",
            "graph": {
                0: [[1, 2], [2, 1]],
                1: [[0, 2], [2, 3]],
                2: [[0, 1], [1, 3]]
            },
            "expected": 3 # Edges (0,2) weight 1, (0,1) weight 2.
        },
        {
            "name": "More Complex Graph",
            "graph": {
                0: [[1, 4], [7, 8]],
                1: [[0, 4], [2, 8], [7, 11]],
                2: [[1, 8], [3, 7], [5, 4]],
                3: [[2, 7], [4, 9], [5, 14]],
                4: [[3, 9], [5, 10]],
                5: [[2, 4], [3, 14], [4, 10], [6, 2]],
                6: [[5, 2], [7, 1], [8, 6]],
                7: [[0, 8], [1, 11], [6, 1], [8, 7]],
                8: [[6, 6], [7, 7]]
            },
            "expected": 41
        },
        {
            "name": "Disconnected Graph",
            "graph": {
                0: [[1, 1]],
                1: [[0, 1]],
                2: [[3, 1]],
                3: [[2, 1]]
            },
            "expected": 0 # As per solution logic, returns 0 for disconnected
        },
        {
            "name": "Single Node Graph",
            "graph": {0: []},
            "expected": 0
        },
        {
            "name": "Empty Graph",
            "graph": {},
            "expected": 0
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            actual_json = prim_mst(test["graph"])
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
                print(f"__FAILED_TEST_INPUT__:graph={test['graph']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:graph={test['graph']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
