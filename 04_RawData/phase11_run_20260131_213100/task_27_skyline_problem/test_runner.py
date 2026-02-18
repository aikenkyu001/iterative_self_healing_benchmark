import sys
import json
import heapq

# Dummy implementation of conceptual functions for testing in case of import error
class DummyMaxHeap:
    def __init__(self):
        self._heap = [] # Use min-heap to simulate max-heap by storing negative values

    def push(self, item):
        heapq.heappush(self._heap, -item)

    def pop(self):
        if self._heap:
            return -heapq.heappop(self._heap)
        return 0

    def peek(self):
        if self._heap:
            return -self._heap[0]
        return 0
    
    def remove(self, item):
        try:
            self._heap.remove(-item)
            heapq.heapify(self._heap)
        except ValueError:
            pass # Item not found, or already removed

def sort_events_dummy(events):
    # Sort events:
    # 1. By x-coordinate
    # 2. If x-coordinates are same, handle start events (type=1) before end events (type=-1)
    # 3. If both are start events, higher height first
    # 4. If both are end events, lower height first
    def custom_sort_key(event):
        x, h, type = event
        if type == 1: # Start event
            return (x, -h) # Process higher start events first
        else: # End event
            return (x, h) # Process lower end events first
    return sorted(events, key=custom_sort_key)


try:
    from solution import skyline_problem
except ImportError:
    def skyline_problem(buildings):
        print("FAILURE: Function 'skyline_problem' not found.", file=sys.stderr)
        return json.dumps([]) # Default to empty list

def run_tests():
    test_cases = [
        {
            "name": "Basic Example",
            "buildings": [[2,9,10],[3,7,15],[5,12,12],[15,20,10],[19,24,8]],
            "expected": [[2,10],[3,15],[7,12],[12,0],[15,10],[20,8],[24,0]]
        },
        {
            "name": "Overlapping Buildings",
            "buildings": [[0,2,3],[2,5,3]],
            "expected": [[0,3],[5,0]]
        },
        {
            "name": "Single Building",
            "buildings": [[0,2,3]],
            "expected": [[0,3],[2,0]]
        },
        {
            "name": "No Buildings",
            "buildings": [],
            "expected": []
        },
        {
            "name": "Buildings with same height",
            "buildings": [[0,2,3],[1,3,3]],
            "expected": [[0,3],[3,0]]
        },
        {
            "name": "Complex Scenario",
            "buildings": [[0,5,3],[2,7,3],[6,10,3],[8,12,3]],
            "expected": [[0,3],[12,0]]
        }
    ]

    all_passed = True
    for test in test_cases:
        sys.stdout.write(f"Running test: {test['name']}\n")
        try:
            actual_json = skyline_problem(test["buildings"])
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
                sys.stdout.write(f"__FAILED_TEST_INPUT__:buildings={test['buildings']}\n")
                sys.stdout.write(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}\n")
                sys.stdout.write(f"__FAILED_TEST_ACTUAL__:{actual_json}\n")
                break
        except Exception as e:
            all_passed = False
            sys.stdout.write(f"FAILURE: Test '{test['name']}' caused an exception: {e}\n")
            sys.stdout.write(f"__FAILED_TEST_INPUT__:buildings={test['buildings']}\n")
            sys.stdout.write(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}\n")
            break
    
    if all_passed:
        sys.stdout.write("SUCCESS\n")
    else:
        sys.stdout.write("FAILURE\n")

if __name__ == "__main__":
    run_tests()
