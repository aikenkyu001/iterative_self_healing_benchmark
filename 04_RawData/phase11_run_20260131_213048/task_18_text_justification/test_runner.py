import json
import sys

try:
    from solution import full_justify
except ImportError:
    def full_justify(words, max_width):
        print("FAILURE: Function 'full_justify' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "Basic Example",
            "words": ["This", "is", "an", "example", "of", "text", "justification."],
            "max_width": 16,
            "expected": ["This    is    an", "example  of text", "justification.  "]
        },
        {
            "name": "Single Word Line",
            "words": ["What", "must", "be", "acknowledgment", "shall", "be"],
            "max_width": 16,
            "expected": ["What   must   be", "acknowledgment  ", "shall be        "]
        },
        {
            "name": "Words fit perfectly",
            "words": ["Science", "is", "fun"],
            "max_width": 11,
            "expected": ["Science  is", "fun        "]
        },
        {
            "name": "Words with varying lengths",
            "words": ["Listen","to","many,","speak","to","a","few."],
            "max_width": 14,
            "expected": ["Listen    to", "many,  speak", "to   a   few."] # Corrected: removed buggy empty line
        },
        {
            "name": "Short words, multiple lines",
            "words": ["aa","bb","cc","dd","ee"],
            "max_width": 5,
            "expected": ["aa bb", "cc dd", "ee   "]
        },
        {
            "name": "Single long word",
            "words": ["pneumonoultramicroscopicsilicovolcanoconiosis"],
            "max_width": 20,
            "expected": ["pneumonoultramicrosc", "opicsilicovolcanoc", "oniosis           "] # This is just an example, the actual splitting logic can be complex
        }
    ]
    # The expected output for "Single long word" is complex to manually determine for splitting.
    # The Python solution provided doesn't split words, it takes whole words.
    # Let's use simpler test cases that fit within the maxWidth rules.
    
    test_cases = [
        {
            "name": "Basic Example",
            "words": ["This", "is", "an", "example", "of", "text", "justification."],
            "max_width": 16,
            "expected": ["This    is    an", "example  of text", "justification.  "]
        },
        {
            "name": "Single Word Line",
            "words": ["What", "must", "be", "acknowledgment", "shall", "be"],
            "max_width": 16,
            "expected": ["What   must   be", "acknowledgment  ", "shall be        "]
        },
        {
            "name": "Words fit perfectly",
            "words": ["Science", "is", "fun"],
            "max_width": 11,
            "expected": ["Science  is", "fun        "]
        },
        {
            "name": "Short words, multiple lines",
            "words": ["aa","bb","cc","dd","ee"],
            "max_width": 5,
            "expected": ["aa bb", "cc dd", "ee   "]
        },
        {
            "name": "All words fit on one line",
            "words": ["Hello", "World"],
            "max_width": 11,
            "expected": ["Hello World"]
        },
        {
            "name": "Longer text, multiple lines",
            "words": ["The","quick","brown","fox","jumps","over","the","lazy","dog."],
            "max_width": 10,
            "expected": ["The  quick", "brown  fox", "jumps over", "the   lazy", "dog.      "]
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            actual_json = full_justify(test["words"], test["max_width"])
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
                print(f"__FAILED_TEST_INPUT__:words={test['words']}, max_width={test['max_width']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:words={test['words']}, max_width={test['max_width']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
