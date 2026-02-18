import sys
import json

try:
    from solution import word_search_ii
except ImportError:
    def word_search_ii(board, words):
        print("FAILURE: Function 'word_search_ii' not found.", file=sys.stderr)
        return json.dumps([])

def run_tests():
    test_cases = [
        {
            "name": "Basic Word Search",
            "board": [
                ["o","a","a","n"],
                ["e","t","a","e"],
                ["i","h","k","r"],
                ["i","f","l","v"]
            ],
            "words": ["oath","pea","eat","rain"],
            "expected": ["oath","eat"]
        },
        {
            "name": "More Complex Grid",
            "board": [
                ["A","B","C","E"],
                ["S","F","C","S"],
                ["A","D","E","E"]
            ],
            "words": ["ABCCED","SEE","ABC","ADEE","ASF","ACESE"],
            "expected": ["ABCCED","SEE","ABC","ADEE", "ASF"]
        },
        {
            "name": "No Words Found",
            "board": [["a","b"],["c","d"]],
            "words": ["abf","ace"],
            "expected": []
        },
        {
            "name": "Words with Duplicates in Board",
            "board": [
                ["a","a"],
                ["a","a"]
            ],
            "words": ["aaaa"],
            "expected": ["aaaa"]
        },
        {
            "name": "Words with Duplicates in Word List",
            "board": [["a","b"]],
            "words": ["ab", "ab"],
            "expected": ["ab"] # Output should only contain unique found words
        }
    ]

    all_passed = True
    for test in test_cases:
        sys.stdout.write(f"Running test: {test['name']}\n")
        try:
            actual_json = word_search_ii(test["board"], test["words"])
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
                sys.stdout.write(f"__FAILED_TEST_INPUT__:board={test['board']}, words={test['words']}\n")
                sys.stdout.write(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}\n")
                sys.stdout.write(f"__FAILED_TEST_ACTUAL__:{actual_json}\n")
                break
        except Exception as e:
            all_passed = False
            sys.stdout.write(f"FAILURE: Test '{test['name']}' caused an exception: {e}\n")
            sys.stdout.write(f"__FAILED_TEST_INPUT__:board={test['board']}, words={test['words']}\n")
            sys.stdout.write(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}\n")
            break
    
    if all_passed:
        sys.stdout.write("SUCCESS\n")
    else:
        sys.stdout.write("FAILURE\n")

if __name__ == "__main__":
    run_tests()
