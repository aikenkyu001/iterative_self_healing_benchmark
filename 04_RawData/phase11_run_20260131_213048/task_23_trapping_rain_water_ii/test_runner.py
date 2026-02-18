import sys
import json

try:
    from solution import trapping_rain_water_ii
except ImportError:
    def trapping_rain_water_ii(height_map):
        print("FAILURE: Function 'trapping_rain_water_ii' not found.", file=sys.stderr)
        return json.dumps(0) # Default to 0

def run_tests():
    test_cases = [
        {
            "name": "Basic 3x3 Map",
            "height_map": [
                [1,4,3],
                [3,2,4],
                [2,3,1]
            ],
            "expected": 1
        },
        {
            "name": "Larger Map with More Water",
            "height_map": [
                [3,3,3,3,3],
                [3,2,2,2,3],
                [3,2,1,2,3],
                [3,2,2,2,3],
                [3,3,3,3,3]
            ],
            "expected": 10
        },
        {
            "name": "No Water Trapped (Flat)",
            "height_map": [
                [1,1,1],
                [1,1,1],
                [1,1,1]
            ],
            "expected": 0
        },
        {
            "name": "No Water Trapped (Slope)",
            "height_map": [
                [1,2,3],
                [1,2,3],
                [1,2,3]
            ],
            "expected": 0
        },
        {
            "name": "Complex Map",
            "height_map": [
                [12,13,1,12],
                [13,4,13,12],
                [13,8,10,12],
                [12,13,12,12],
                [13,13,13,13]
            ],
            "expected": 14
        },
        {
            "name": "Empty Map",
            "height_map": [],
            "expected": 0
        },
        {
            "name": "Single Row",
            "height_map": [
                [1,2,1]
            ],
            "expected": 0
        },
        {
            "name": "Single Column",
            "height_map": [
                [1],
                [2],
                [1]
            ],
            "expected": 0
        }
    ]

    all_passed = True
    for test in test_cases:
        sys.stdout.write(f"Running test: {test['name']}\n")
        try:
            actual_json = trapping_rain_water_ii(test["height_map"])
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
                sys.stdout.write(f"__FAILED_TEST_INPUT__:height_map={test['height_map']}\n")
                sys.stdout.write(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}\n")
                sys.stdout.write(f"__FAILED_TEST_ACTUAL__:{actual_json}\n")
                break
        except Exception as e:
            all_passed = False
            sys.stdout.write(f"FAILURE: Test '{test['name']}' caused an exception: {e}\n")
            sys.stdout.write(f"__FAILED_TEST_INPUT__:height_map={test['height_map']}\n")
            sys.stdout.write(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}\n")
            break
    
    if all_passed:
        sys.stdout.write("SUCCESS\n")
    else:
        sys.stdout.write("FAILURE\n")

if __name__ == "__main__":
    run_tests()
