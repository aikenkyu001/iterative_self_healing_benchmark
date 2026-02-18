import json
import sys
import math

try:
    from solution import fractional_knapsack
except ImportError:
    def fractional_knapsack(weights, values, capacity):
        print("FAILURE: Function 'fractional_knapsack' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "Basic Case",
            "weights": [10, 20, 30],
            "values": [60, 100, 120],
            "capacity": 50,
            "expected": 240.0
        },
        {
            "name": "Another Basic Case",
            "weights": [10, 40, 20],
            "values": [60, 40, 100],
            "capacity": 50,
            "expected": 180.0
        },
        {
            "name": "Empty items",
            "weights": [],
            "values": [],
            "capacity": 100,
            "expected": 0.0
        },
        {
            "name": "Zero capacity",
            "weights": [10, 20],
            "values": [100, 200],
            "capacity": 0,
            "expected": 0.0
        },
        {
            "name": "All items fit",
            "weights": [5, 5, 5],
            "values": [10, 20, 30],
            "capacity": 20,
            "expected": 60.0 # Take all
        },
        {
            "name": "One item, fractional",
            "weights": [100],
            "values": [1000],
            "capacity": 50,
            "expected": 500.0
        },
        {
            "name": "Items with zero weight (should be handled by solution or assume positive weights)",
            "weights": [0, 10, 20],
            "values": [50, 60, 100],
            "capacity": 30,
            "expected": 160.0 # 50 (from 0-weight item) + (10kg of 60vpu) + (20kg of 100vpu)
                                # The Python solution handles weights > 0
                                # My solution: (6,10,60), (5,20,100) are the only valid items
                                # cap=30. take (6,10,60) -> cap=20, val=60
                                # take (5,20,100) -> cap=0, val=60+100=160.
                                # Correct, assuming 0-weight items are skipped.
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            actual_json = fractional_knapsack(test["weights"], test["values"], test["capacity"])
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

            
            # Compare floats with a small tolerance
            if math.isclose(actual_result, test["expected"], rel_tol=1e-9):
                pass
            else:
                all_passed = False
                print("FAILURE")
                print(f"__FAILED_TEST_INPUT__:weights={test['weights']}, values={test['values']}, capacity={test['capacity']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:weights={test['weights']}, values={test['values']}, capacity={test['capacity']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
