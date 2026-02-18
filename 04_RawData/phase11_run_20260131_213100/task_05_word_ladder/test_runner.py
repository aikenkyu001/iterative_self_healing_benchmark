import json
import sys

try:
    from solution import word_ladder
except ImportError:
    def word_ladder(beginWord, endWord, wordList):
        print("FAILURE: Function 'word_ladder' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "Basic Ladder",
            "beginWord": "hit",
            "endWord": "cog",
            "wordList": ["hot","dot","dog","lot","log","cog"],
            "expected": 5
        },
        {
            "name": "No Path",
            "beginWord": "hit",
            "endWord": "cog",
            "wordList": ["hot","dot","dog","lot","log"],
            "expected": 0
        },
        {
            "name": "Direct Transformation",
            "beginWord": "a",
            "endWord": "c",
            "wordList": ["a", "b", "c"],
            "expected": 2 # a -> b -> c
        },
        {
            "name": "Empty wordList",
            "beginWord": "a",
            "endWord": "c",
            "wordList": [],
            "expected": 0
        },
        {
            "name": "Begin equals End",
            "beginWord": "hit",
            "endWord": "hit",
            "wordList": ["hit", "hot"],
            "expected": 1
        },
        {
            "name": "Complex Path",
            "beginWord": "red",
            "endWord": "tax",
            "wordList": ["ted","tex","red","rex","tax","tad"],
            "expected": 4 # red -> ted -> tex -> tax
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            actual_json = word_ladder(test["beginWord"], test["endWord"], test["wordList"])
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
                print(f"__FAILED_TEST_INPUT__:beginWord={test['beginWord']}, endWord={test['endWord']}, wordList={test['wordList']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:beginWord={test['beginWord']}, endWord={test['endWord']}, wordList={test['wordList']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
