import json
import random
import sys
from solution import procedural_quicksort

def run_test(test_name, input_list):
    print(f"Running test: {test_name}")
    try:
        # The function is expected to return a JSON string
        result_json = procedural_quicksort(input_list)
        result_list = json.loads(result_json)
        
        expected_list = sorted(input_list)
        
        if result_list == expected_list:
            print(f"SUCCESS: Test '{test_name}' passed.")
            return True
        else:
            print(f"FAILURE: Test '{test_name}' failed.")
            print(f"__FAILED_TEST_INPUT__:{input_list}")
            print(f"__FAILED_TEST_EXPECTED__:{expected_list}")
            print(f"__FAILED_TEST_ACTUAL__:{result_list}")
            return False
    except Exception as e:
        print(f"FAILURE: Test '{test_name}' caused an exception: {e}")
        print(f"__FAILED_TEST_INPUT__:{input_list}")
        print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
        return False

def main():
    tests = [
        ("Empty List", []),
        ("Single Element", [5]),
        ("Already Sorted", [1, 2, 3, 4, 5, 6]),
        ("Reversed", [10, 8, 6, 4, 2, 0]),
        ("With Duplicates", [5, 3, 8, 6, 3, 5, 9, 8]),
        ("Random Small", random.sample(range(20), 10)),
        ("Random Medium", random.sample(range(100), 50)),
    ]
    
    all_passed = True
    for name, input_data in tests:
        if not run_test(name, input_data):
            all_passed = False
            # Stop on first failure
            break 
            
    if all_passed:
        print("\nSUCCESS")
    else:
        print("\nFAILURE")
        sys.exit(1)

if __name__ == "__main__":
    main()
