import json
import sys

try:
    from solution import verify_topological_sort
except ImportError:
    def verify_topological_sort(graph, order):
        print("FAILURE: Function 'verify_topological_sort' not found.", file=sys.stderr)
        return None

def run_tests():
    test_cases = [
        {
            "name": "Valid Order 1",
            "graph": [[1, 2], [3], [3], []], # 0 -> 1, 0 -> 2, 1 -> 3, 2 -> 3
            "order": [0, 1, 2, 3],
            "expected": True
        },
        {
            "name": "Valid Order 2",
            "graph": [[1, 2], [3], [3], []],
            "order": [0, 2, 1, 3],
            "expected": True
        },
        {
            "name": "Invalid Order (Edge Violation)",
            "graph": [[1, 2], [3], [3], []],
            "order": [1, 0, 2, 3], # 1 appears before 0, but 0 -> 1 exists
            "expected": False
        },
        {
            "name": "Invalid Order (Missing Node)",
            "graph": [[1], [2], [], []], # Nodes 0, 1, 2
            "order": [0, 1], # Missing node 2
            "expected": False
        },
        {
            "name": "Graph with no edges",
            "graph": [[], [], []],
            "order": [0, 1, 2],
            "expected": True
        },
        {
            "name": "Empty Graph",
            "graph": [],
            "order": [],
            "expected": True
        },
        {
            "name": "Single Node",
            "graph": [[]],
            "order": [0],
            "expected": True
        },
        {
            "name": "More nodes in order than graph",
            "graph": [[1], []],
            "order": [0, 1, 2], # Node 2 is not in graph
            "expected": False
        }
    ]

    all_passed = True
    for test in test_cases:
        try:
            actual_json = verify_topological_sort(test["graph"], test["order"])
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
                print(f"__FAILED_TEST_INPUT__:graph={test['graph']}, order={test['order']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:graph={test['graph']}, order={test['order']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
