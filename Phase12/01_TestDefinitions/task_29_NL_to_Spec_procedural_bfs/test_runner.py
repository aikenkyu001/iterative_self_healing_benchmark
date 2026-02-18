import json
import sys
from solution import procedural_bfs

def run_test(test_name, graph, start_node, expected_bfs_order):
    print(f"Running test: {test_name}")
    try:
        result_json = procedural_bfs(graph, start_node)
        result_list = json.loads(result_json)
        
        if result_list == expected_bfs_order:
            print(f"SUCCESS: Test '{test_name}' passed.")
            return True
        else:
            print(f"FAILURE: Test '{test_name}' failed.")
            print(f"__FAILED_TEST_INPUT__:graph={graph}, start_node='{start_node}'")
            print(f"__FAILED_TEST_EXPECTED__:{expected_bfs_order}")
            print(f"__FAILED_TEST_ACTUAL__:{result_list}")
            return False
    except Exception as e:
        print(f"FAILURE: Test '{test_name}' caused an exception: {e}")
        print(f"__FAILED_TEST_INPUT__:graph={graph}, start_node='{start_node}'")
        print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
        return False

def main():
    # Graph is represented as an adjacency list (dictionary)
    graph1 = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }
    
    graph2 = {
        'A': ['B'],
        'B': ['C'],
        'C': ['D'],
        'D': ['A'] # Cycle
    }
    
    graph3 = {
        'A': ['B'],
        'B': [],
        'C': ['D'], # Disconnected component
        'D': []
    }

    tests = [
        ("Simple Graph", graph1, 'A', ['A', 'B', 'C', 'D', 'E', 'F']),
        ("Cycle Graph", graph2, 'A', ['A', 'B', 'C', 'D']),
        ("Disconnected Graph", graph3, 'A', ['A', 'B']),
        ("Node Not In Graph", graph1, 'Z', []),
        ("Single Node Graph", {'A': []}, 'A', ['A']),
    ]
    
    all_passed = True
    for name, graph, start, expected in tests:
        if not run_test(name, graph, start, expected):
            all_passed = False
            break
            
    if all_passed:
        print("\nSUCCESS")
    else:
        print("\nFAILURE")
        sys.exit(1)

if __name__ == "__main__":
    main()
