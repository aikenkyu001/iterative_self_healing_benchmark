import json
import sys
from solution import procedural_matrix_multiplication

def run_test(test_name, matrix_a, matrix_b, expected_result):
    print(f"Running test: {test_name}")
    try:
        result_json = procedural_matrix_multiplication(matrix_a, matrix_b)
        result = json.loads(result_json)
        
        if result == expected_result:
            print(f"SUCCESS: Test '{test_name}' passed.")
            return True
        else:
            print(f"FAILURE: Test '{test_name}' failed.")
            print(f"__FAILED_TEST_INPUT__:matrix_a={matrix_a}, matrix_b={matrix_b}")
            print(f"__FAILED_TEST_EXPECTED__:{expected_result}")
            print(f"__FAILED_TEST_ACTUAL__:{result}")
            return False
    except Exception as e:
        print(f"FAILURE: Test '{test_name}' caused an exception: {e}")
        print(f"__FAILED_TEST_INPUT__:matrix_a={matrix_a}, matrix_b={matrix_b}")
        print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
        return False

def main():
    tests = [
        ("2x3 and 3x2", [[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]], [[58, 64], [139, 154]]),
        ("Square Matrices", [[1, 2], [3, 4]], [[5, 6], [7, 8]], [[19, 22], [43, 50]]),
        ("Identity Matrix", [[1, 2, 3]], [[1, 0, 0], [0, 1, 0], [0, 0, 1]], [[1, 2, 3]]),
        ("Incompatible Dimensions", [[1, 2]], [[1, 2]], "Error: Incompatible dimensions for matrix multiplication"),
        ("Empty Matrices", [], [], []),
    ]
    
    all_passed = True
    for name, mat_a, mat_b, expected in tests:
        if not run_test(name, mat_a, mat_b, expected):
            all_passed = False
            break
            
    if all_passed:
        print("\nSUCCESS")
    else:
        print("\nFAILURE")
        sys.exit(1)

if __name__ == "__main__":
    main()
