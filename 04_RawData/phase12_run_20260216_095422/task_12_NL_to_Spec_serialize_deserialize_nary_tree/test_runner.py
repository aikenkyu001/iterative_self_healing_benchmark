import sys
import json
import collections

# Dummy implementations in case of ImportError
try:
    # Import the LLM's Node class from solution.py
    from solution import Node, serialize_nary_tree, deserialize_nary_tree
except ImportError:
    # Fallback: Define a simple Node class for N-ary tree if not found in solution.py
    class Node:
        def __init__(self, value=None, children=None):
            self.value = value
            self.children = children if children is not None else []

        # For easy comparison in tests, and to make it JSON serializable
        def to_dict(self):
            return {
                'value': self.value,
                'children': [child.to_dict() for child in self.children]
            } if self.value is not None else None

        # For robust comparison if order matters
        def __eq__(self, other):
            if not isinstance(other, Node):
                return NotImplemented
            return self.value == other.value and self.children == other.children

        def __repr__(self):
            return f"Node({self.value}, {self.children})"

    def serialize_nary_tree(root):
        print("FAILURE: Function 'serialize_nary_tree' not found.", file=sys.stderr)
        return json.dumps([])
    def deserialize_nary_tree(data):
        print("FAILURE: Function 'deserialize_nary_tree' not found.", file=sys.stderr)
        return json.dumps(None)

def run_tests():
    # Helper to build a tree from a nested list structure for easier test case definition
    def build_tree_from_list(data):
        if not data:
            return None
        root_val = data[0] if data else None # Handle None case for root_val
        if root_val is None:
            return None
        
        root = Node(root_val)
        queue = collections.deque([root])
        data_idx = 1 # Start from children data

        while queue and data_idx < len(data):
            parent = queue.popleft()
            if parent: # Only process non-null parents
                children_list = data[data_idx]
                if children_list is not None:
                    for child_val in children_list:
                        if child_val is not None:
                            child_node = Node(child_val)
                            parent.children.append(child_node)
                            queue.append(child_node)
                        else:
                            parent.children.append(None)
                            queue.append(None) # Push None to queue to maintain level order
                data_idx += 1
        return root

    test_cases = [
        {
            "name": "Basic N-ary Tree",
            "tree_structure": [1, [3,2,4], [5,6]], # Root 1, children 3,2,4. 3's children 5,6.
            "expected_serialize": [1, 3, 3, 2, 2, 0, 4, 0, 5, 0, 6, 0],
        },
        {
            "name": "Empty Tree",
            "tree_structure": None,
            "expected_serialize": []
        },
        {
            "name": "Single Node Tree",
            "tree_structure": [1, []],
            "expected_serialize": [1,0]
        },
        {
            "name": "Tree with Null Children",
            "tree_structure": [1, [None, 3]],
            "expected_serialize": [1,2,'#',0,3,0]
        },
        {
            "name": "Complex Tree",
            "tree_structure": [1, [2,3,4], [5,6,7], [], [8,9]],
            "expected_serialize": [1,3,2,3,3,0,4,2,5,0,6,0,7,0,8,0,9,0]
        }
    ]

    all_passed = True
    for test in test_cases:
        sys.stdout.write(f"Running test: {test['name']}\n")
        try:
            # Build original tree
            original_root = build_tree_from_list(test["tree_structure"])

            # Serialize
            serialized_json = serialize_nary_tree(original_root)
            serialized_result = json.loads(serialized_json)

            # Compare serialized with expected_serialize
            if serialized_result != test["expected_serialize"]:
                all_passed = False
                sys.stdout.write(f"FAILURE: Test '{test['name']}' failed serialization. Expected {test['expected_serialize']}, got {serialized_result}\n")
                sys.stdout.write(f"__FAILED_TEST_INPUT__:tree_structure={test['tree_structure']}\n")
                sys.stdout.write(f"__FAILED_TEST_EXPECTED_SERIALIZE__:{json.dumps(test['expected_serialize'])}\n")
                sys.stdout.write(f"__FAILED_TEST_ACTUAL_SERIALIZE__:{serialized_json}\n")
                break

            # Deserialize
            deserialized_root = deserialize_nary_tree(serialized_result)
            
            # Re-serialize the deserialized tree
            re_serialized_json = serialize_nary_tree(deserialized_root)
            re_serialized_result = json.loads(re_serialized_json)

            # Compare re-serialized with original serialized result
            if re_serialized_result == serialized_result:
                pass
            else:
                all_passed = False
                sys.stdout.write(f"FAILURE: Test '{test['name']}' failed deserialization/re-serialization. Original serialized: {serialized_result}, re-serialized: {re_serialized_result}\n")
                sys.stdout.write(f"__FAILED_TEST_INPUT__:tree_structure={test['tree_structure']}\n")
                sys.stdout.write(f"__FAILED_TEST_EXPECTED_RE_SERIALIZE__:{json.dumps(serialized_result)}\n")
                sys.stdout.write(f"__FAILED_TEST_ACTUAL_RE_SERIALIZE__:{re_serialized_json}\n")
                break
        except Exception as e:
            all_passed = False
            sys.stdout.write(f"FAILURE: Test '{test['name']}' caused an exception: {e}\n")
            sys.stdout.write(f"__FAILED_TEST_INPUT__:tree_structure={test['tree_structure']}\n")
            sys.stdout.write(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}\n")
            break
    
    if all_passed:
        sys.stdout.write("SUCCESS\n")
    else:
        sys.stdout.write("FAILURE\n")

if __name__ == "__main__":
    run_tests()
