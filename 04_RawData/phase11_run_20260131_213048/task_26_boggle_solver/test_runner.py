import sys
import json

try:
    from solution import boggle_solver
except ImportError:
    def boggle_solver(board, dictionary):
        print("FAILURE: Function 'boggle_solver' not found.", file=sys.stderr)
        return json.dumps([]) # Default to empty list

def run_tests():
    test_cases = [
        {
            "name": "Basic Boggle Board",
            "board": [
                ["A","B","C","E"],
                ["S","F","C","S"],
                ["A","D","E","E"]
            ],
            "dictionary": ["ABCCED","SEE","ABC","ADEE","SFCE","ASDF"],
            "expected": ["ABC", "ABCCED", "ADEE", "SEE", "SFCE", "ASDF"]
        },
        {
            "name": "Another Example",
            "board": [
                ["o","a","a","n"],
                ["e","t","a","e"],
                ["i","h","k","r"],
                ["i","f","l","v"]
            ],
            "dictionary": ["oath","pea","eat","rain","hif","leaf"],
            "expected": ["eat", "hif", "oath"]
        },
        {
            "name": "No Words Found",
            "board": [["X","Y"],["Z","W"]],
            "dictionary": ["AB","XY"],
            "expected": ["XY"]
        },
        {
            "name": "Single Letter Words (not typically in Boggle but for test)",
            "board": [["a"]],
            "dictionary": ["a"],
            "expected": ["a"]
        }
    ]

    all_passed = True
    for test in test_cases:
        sys.stdout.write(f"Running test: {test['name']}\n")
        try:
            actual_json = boggle_solver(test["board"], test["dictionary"])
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

            
            # Sort both lists for consistent comparison, as order of discovery might vary
            actual_result.sort()
            test["expected"].sort()

            if actual_result == test["expected"]:
                pass
            else:
                all_passed = False
                sys.stdout.write(f"FAILURE: Test '{test['name']}' failed.\n")
                sys.stdout.write(f"__FAILED_TEST_INPUT__:board={test['board']}, dictionary={test['dictionary']}\n")
                sys.stdout.write(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}\n")
                sys.stdout.write(f"__FAILED_TEST_ACTUAL__:{actual_json}\n")
                break
        except Exception as e:
            all_passed = False
            sys.stdout.write(f"FAILURE: Test '{test['name']}' caused an exception: {e}\n")
            sys.stdout.write(f"__FAILED_TEST_INPUT__:board={test['board']}, dictionary={test['dictionary']}\n")
            sys.stdout.write(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}\n")
            break
    
    if all_passed:
        sys.stdout.write("SUCCESS\n")
    else:
        sys.stdout.write("FAILURE\n")

if __name__ == "__main__":
    run_tests()
