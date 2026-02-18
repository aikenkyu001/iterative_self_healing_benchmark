import sys
import json

try:
    from solution import dijkstra_shortest_path
except ImportError:
    def dijkstra_shortest_path(num_nodes, edges, start_node):
        print("FAILURE: Function 'dijkstra_shortest_path' not found.", file=sys.stderr)
        return json.dumps([]) # Default to empty list

def run_tests():
    test_cases = [
        {
            "name": "Basic Graph",
            "num_nodes": 6,
            "edges": [[0,1,4],[0,2,2],[1,3,5],[2,1,1],[2,3,8],[2,4,10],[3,4,2],[4,5,6]],
            "start_node": 0,
            "expected": [0,3,2,8,10,16]
        },
        {
            "name": "Disconnected Graph",
            "num_nodes": 3,
            "edges": [[0,1,1]],
            "start_node": 0,
            "expected": [0,1,float('inf')]
        },
        {
            "name": "Single Node Graph",
            "num_nodes": 1,
            "edges": [],
            "start_node": 0,
            "expected": [0]
        },
        {
            "name": "Another Complex Graph",
            "num_nodes": 5,
            "edges": [
                [0,1,10],[0,2,3],
                [1,2,1],[1,3,2],
                [2,1,1],[2,3,8],[2,4,2],
                [3,4,5],
                [4,3,3]
            ],
            "start_node": 0,
            "expected": [0,4,3,6,5] # distances from node 0
        }
    ]

    all_passed = True
    for test in test_cases:
        sys.stdout.write(f"Running test: {test['name']}\n")
        try:
            actual_json = dijkstra_shortest_path(test["num_nodes"], test["edges"], test["start_node"])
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

            
            # Convert infinities in actual result to string "Infinity" for comparison if needed
            # Or make sure expected also uses float('inf')
            
            # Python's json.dumps does not handle float('inf') directly.
            # So, we need to convert float('inf') in expected to a string for robust comparison,
            # or handle it during deserialization if JSON.
            # Assuming the LLM returns "Infinity" for inf.
            # For this test, we'll convert both to a comparable format, e.g., strings.

            comparable_actual = [str(x) if x == float('inf') else x for x in actual_result]
            comparable_expected = [str(x) if x == float('inf') else x for x in test["expected"]]

            if comparable_actual == comparable_expected:
                pass
            else:
                all_passed = False
                sys.stdout.write(f"FAILURE: Test '{test['name']}' failed.\n")
                sys.stdout.write(f"__FAILED_TEST_INPUT__:num_nodes={test['num_nodes']}, edges={test['edges']}, start_node={test['start_node']}\n")
                sys.stdout.write(f"__FAILED_TEST_EXPECTED__:{json.dumps(comparable_expected)}\n")
                sys.stdout.write(f"__FAILED_TEST_ACTUAL__:{json.dumps(comparable_actual)}\n")
                break
        except Exception as e:
            all_passed = False
            sys.stdout.write(f"FAILURE: Test '{test['name']}' caused an exception: {e}\n")
            sys.stdout.write(f"__FAILED_TEST_INPUT__:num_nodes={test['num_nodes']}, edges={test['edges']}, start_node={test['start_node']}\n")
            sys.stdout.write(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}\n")
            break
    
    if all_passed:
        sys.stdout.write("SUCCESS\n")
    else:
        sys.stdout.write("FAILURE\n")

if __name__ == "__main__":
    run_tests()
