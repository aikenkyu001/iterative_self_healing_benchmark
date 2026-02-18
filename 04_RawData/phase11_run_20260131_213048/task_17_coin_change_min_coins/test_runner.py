import json
import sys

try:
    from solution import coin_change
except ImportError:
    def coin_change(coins, amount):
        print("FAILURE: Function 'coin_change' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "Basic Case 1",
            "coins": [1, 2, 5],
            "amount": 11,
            "expected": 3
        },
        {
            "name": "Basic Case 2 (Impossible)",
            "coins": [2],
            "amount": 3,
            "expected": -1
        },
        {
            "name": "Amount is Zero",
            "coins": [1],
            "amount": 0,
            "expected": 0
        },
        {
            "name": "Single Coin Type",
            "coins": [3],
            "amount": 9,
            "expected": 3
        },
        {
            "name": "Multiple Solutions",
            "coins": [1, 3, 4, 5],
            "amount": 7,
            "expected": 2 # (3+4) or (1+1+5) or (1+1+1+4)
        },
        {
            "name": "Larger Amount, diverse coins",
            "coins": [1, 7, 10, 24, 29, 31, 33],
            "amount": 70,
            "expected": 3 # (33+33+4) no. (10+10+10+10+10+10+10) no. (29+31+10) no. (24+24+24) no. (7*10) no. (33*2 + 4) -> 29+29+... (10+...)
                         # (7+7+7+7+7+7+7+7+7+7) (10*7)
                         # (29+29+7+1+1+1+1+1)
                         # Expected is 3 (e.g., 29+31+10)
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            actual_json = coin_change(test["coins"], test["amount"])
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
                print(f"__FAILED_TEST_INPUT__:coins={test['coins']}, amount={test['amount']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:coins={test['coins']}, amount={test['amount']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
