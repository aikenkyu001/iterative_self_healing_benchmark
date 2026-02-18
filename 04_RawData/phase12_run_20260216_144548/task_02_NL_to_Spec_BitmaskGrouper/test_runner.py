import json
import sys

try:
    from solution import custom_bitmask_grouper
except ImportError:
    def custom_bitmask_grouper(numbers, bitmask):
        print("FAILURE: Function 'custom_bitmask_grouper' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "Basic test with bitmask 1",
            "numbers": [1, 2, 3, 4, 5],
            "bitmask": 1,
            "expected": {"zero": [2, 4], "non_zero": [1, 3, 5]}
        },
        {
            "name": "Basic test with bitmask 2",
            "numbers": [1, 2, 3, 4, 5],
            "bitmask": 2,
            "expected": {"zero": [1, 4, 5], "non_zero": [2, 3]}
        },
        {
            "name": "All zero",
            "numbers": [0, 4, 8],
            "bitmask": 3, # 0b11
            "expected": {"zero": [0, 4, 8], "non_zero": []}
        },
        {
            "name": "All non-zero",
            "numbers": [1, 3, 5],
            "bitmask": 1,
            "expected": {"zero": [], "non_zero": [1, 3, 5]}
        },
        {
            "name": "Empty list",
            "numbers": [],
            "bitmask": 7,
            "expected": {"zero": [], "non_zero": []}
        },
        {
            "name": "Larger numbers",
            "numbers": [10, 20, 30, 40, 50], # 10=0b1010, 20=0b10100, 30=0b11110, 40=0b101000, 50=0b110010
            "bitmask": 6, # 0b110
            "expected": {"zero": [40], "non_zero": [10, 20, 30, 50]} # 10&6=2, 20&6=4, 30&6=6, 40&6=0, 50&6=2
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            actual_json = custom_bitmask_grouper(test["numbers"], test["bitmask"])
            actual_dict = json.loads(actual_json)
            
            # Sort lists within dicts for consistent comparison
            expected_dict_sorted = {k: sorted(v) for k, v in test["expected"].items()}
            actual_dict_sorted = {k: sorted(v) for k, v in actual_dict.items()}

            if actual_dict_sorted == expected_dict_sorted:
                pass
            else:
                all_passed = False
                print("FAILURE")
                print(f"__FAILED_TEST_INPUT__:numbers={test['numbers']}, bitmask={test['bitmask']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:numbers={test['numbers']}, bitmask={test['bitmask']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
