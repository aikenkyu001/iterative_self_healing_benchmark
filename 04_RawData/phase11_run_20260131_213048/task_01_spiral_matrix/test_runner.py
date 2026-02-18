import json
import sys

# This imports the "solution.py" file from the same directory.
# In the actual test run, this part will be replaced by the LLM's generated code.
try:
    from solution import spiral_matrix_traversal
except ImportError:
    # This is a placeholder for the testing infrastructure.
    # The actual function will be defined in the LLM's generated code block.
    def spiral_matrix_traversal(matrix):
        print("FAILURE: Function 'spiral_matrix_traversal' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "3x3 Square Matrix",
            "input": [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
            "expected": [1, 2, 3, 6, 9, 8, 7, 4, 5]
        },
        {
            "name": "3x4 Rectangular Matrix",
            "input": [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
            "expected": [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
        },
        {
            "name": "Single Row",
            "input": [[1, 2, 3, 4]],
            "expected": [1, 2, 3, 4]
        },
        {
            "name": "Single Column",
            "input": [[1], [2], [3], [4]],
            "expected": [1, 2, 3, 4]
        },
        {
            "name": "Single Element",
            "input": [[5]],
            "expected": [5]
        },
        {
            "name": "Empty Matrix",
            "input": [],
            "expected": []
        },
        {
            "name": "Empty Inner List",
            "input": [[]],
            "expected": []
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            # The solution is expected to return a JSON string
            actual_json = spiral_matrix_traversal(test["input"])
            actual_list = json.loads(actual_json)
            
            if actual_list == test["expected"]:
                # Test passed, do nothing
                pass
            else:
                all_passed = False
                print("FAILURE")
                print(f"__FAILED_TEST_INPUT__:{test['input']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break # Stop on first failure
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:{test['input']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
