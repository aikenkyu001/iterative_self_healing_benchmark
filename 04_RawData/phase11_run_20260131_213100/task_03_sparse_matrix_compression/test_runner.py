import json
import sys

try:
    from solution import compress_sparse_matrix
except ImportError:
    def compress_sparse_matrix(matrix):
        print("FAILURE: Function 'compress_sparse_matrix' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "Basic Sparse Matrix 3x3",
            "input": [[1, 0, 0], [0, 5, 0], [0, 0, 9]],
            "expected_compressed": [[0, 0, 1], [1, 1, 5], [2, 2, 9]],
            "expected_decompressed": [[1, 0, 0], [0, 5, 0], [0, 0, 9]]
        },
        {
            "name": "Dense Matrix 2x2",
            "input": [[1, 2], [3, 4]],
            "expected_compressed": [[0, 0, 1], [0, 1, 2], [1, 0, 3], [1, 1, 4]],
            "expected_decompressed": [[1, 2], [3, 4]]
        },
        {
            "name": "Empty Matrix",
            "input": [],
            "expected_compressed": [],
            "expected_decompressed": []
        },
        {
            "name": "Matrix with Empty Rows",
            "input": [[0,0],[],[0,0]],
            "expected_compressed": [],
            "expected_decompressed": [[0,0],[0,0],[0,0]] # Corrected to rectangular form based on max cols
        },
        {
            "name": "Larger Sparse Matrix",
            "input": [[0, 0, 0, 0, 1], [0, 0, 0, 0, 0], [0, 0, 5, 0, 0], [0, 0, 0, 0, 0], [9, 0, 0, 0, 0]],
            "expected_compressed": [[0, 4, 1], [2, 2, 5], [4, 0, 9]],
            "expected_decompressed": [[0, 0, 0, 0, 1], [0, 0, 0, 0, 0], [0, 0, 5, 0, 0], [0, 0, 0, 0, 0], [9, 0, 0, 0, 0]]
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            actual_json = compress_sparse_matrix(test["input"])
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

            
            # Sort compressed form for consistent comparison
            actual_compressed_sorted = sorted(actual_result.get("compressed_form", []))
            expected_compressed_sorted = sorted(test["expected_compressed"])

            if actual_compressed_sorted == expected_compressed_sorted and \
               actual_result.get("decompressed_form") == test["expected_decompressed"]:
                pass
            else:
                all_passed = False
                print("FAILURE")
                print(f"__FAILED_TEST_INPUT__:{test['input']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps({'compressed_form': test['expected_compressed'], 'decompressed_form': test['expected_decompressed']})}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:{test['input']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps({'compressed_form': test['expected_compressed'], 'decompressed_form': test['expected_decompressed']})}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
