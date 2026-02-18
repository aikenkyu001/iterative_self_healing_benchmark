import sys
import json
import heapq # Required for DummyMinHeap

class DummyMinHeap:
    def __init__(self):
        self._heap = []

    def push(self, item):
        heapq.heappush(self._heap, item)

    def pop(self):
        if self._heap:
            return heapq.heappop(self._heap)
        return None # Or raise error

    def is_empty(self):
        return not bool(self._heap)

try:
    from solution import merge_k_sorted_lists
except ImportError:
    def merge_k_sorted_lists(lists):
        print("FAILURE: Function 'merge_k_sorted_lists' not found.", file=sys.stderr)
        return json.dumps([]) # Default to empty list

def run_tests():
    test_cases = [
        {
            "name": "Basic Example",
            "lists": [[1,4,5],[1,3,4],[2,6]],
            "expected": [1,1,2,3,4,4,5,6]
        },
        {
            "name": "Empty Lists",
            "lists": [[],[],[]],
            "expected": []
        },
        {
            "name": "Single List",
            "lists": [[1,2,3,4,5]],
            "expected": [1,2,3,4,5]
        },
        {
            "name": "Mixed Empty and Non-empty",
            "lists": [[], [1,5,9], [], [2,3,10]],
            "expected": [1,2,3,5,9,10]
        },
        {
            "name": "Longer Lists",
            "lists": [[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15]],
            "expected": [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
        }
    ]

    all_passed = True
    for test in test_cases:
        sys.stdout.write(f"Running test: {test['name']}\n")
        try:
            actual_json = merge_k_sorted_lists(test["lists"])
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
                sys.stdout.write(f"FAILURE: Test '{test['name']}' failed.\n")
                sys.stdout.write(f"__FAILED_TEST_INPUT__:lists={test['lists']}\n")
                sys.stdout.write(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}\n")
                sys.stdout.write(f"__FAILED_TEST_ACTUAL__:{actual_json}\n")
                break
        except Exception as e:
            all_passed = False
            sys.stdout.write(f"FAILURE: Test '{test['name']}' caused an exception: {e}\n")
            sys.stdout.write(f"__FAILED_TEST_INPUT__:lists={test['lists']}\n")
            sys.stdout.write(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}\n")
            break
    
    if all_passed:
        sys.stdout.write("SUCCESS\n")
    else:
        sys.stdout.write("FAILURE\n")

if __name__ == "__main__":
    run_tests()
