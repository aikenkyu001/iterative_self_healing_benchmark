import json
import sys

try:
    from solution import labyrinth_pathfinder
except ImportError:
    def labyrinth_pathfinder(labyrinth, start, end):
        print("FAILURE: Function 'labyrinth_pathfinder' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "Basic Path Exists",
            "labyrinth": [[0, 1, 0, 0], [0, 0, 0, 1], [0, 1, 0, 0]],
            "start": [0, 0],
            "end": [2, 2],
            "expected": True
        },
        {
            "name": "No Path Exists",
            "labyrinth": [[0, 1, 0], [0, 1, 0], [0, 1, 0]],
            "start": [0, 0],
            "end": [0, 2],
            "expected": False
        },
        {
            "name": "Start is End",
            "labyrinth": [[0, 0], [0, 0]],
            "start": [0, 0],
            "end": [0, 0],
            "expected": True
        },
        {
            "name": "Blocked Start",
            "labyrinth": [[1, 0], [0, 0]],
            "start": [0, 0],
            "end": [1, 1],
            "expected": False
        },
        {
            "name": "Blocked End",
            "labyrinth": [[0, 0], [0, 1]],
            "start": [0, 0],
            "end": [1, 1],
            "expected": False
        },
        {
            "name": "Empty Labyrinth",
            "labyrinth": [],
            "start": [0, 0],
            "end": [0, 0],
            "expected": False # Or handle gracefully depending on spec
        },
        {
            "name": "Labyrinth with single row, no path",
            "labyrinth": [[0, 1, 0]],
            "start": [0, 0],
            "end": [0, 2],
            "expected": False
        },
        {
            "name": "Labyrinth with single row, path exists",
            "labyrinth": [[0, 0, 0]],
            "start": [0, 0],
            "end": [0, 2],
            "expected": True
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            actual_json = labyrinth_pathfinder(test["labyrinth"], test["start"], test["end"])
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
                print(f"__FAILED_TEST_INPUT__:labyrinth={test['labyrinth']}, start={test['start']}, end={test['end']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:labyrinth={test['labyrinth']}, start={test['start']}, end={test['end']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
