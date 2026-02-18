import json
import collections

class Node:
    def __init__(self, value=None, children=None):
        self.value = value
        self.children = children if children is not None else []

def serialize_nary_tree(root: 'Node') -> str:
    if root is None:
        return json.dumps(['#', 0])
    
    result = []
    queue = collections.deque([root])
    
    while queue:
        node = queue.popleft()
        
        if node is None:
            continue
        
        result.append(str(node.value))
        result.append(len(node.children))
        
        for child in node.children:
            queue.append(child)
    
    return json.dumps(result)

def deserialize_nary_tree(data: list) -> 'Node':
    if not data:
        return None
    
    data_iterator = iter(data)
    root_value = next(data_iterator)
    if root_value == '#':
        _ = next(data_iterator)  # Consume the num_children for the null root
        children_count = int(next(data_iterator))  # Store children count
        return None, children_count
    
    root_num_children = int(next(data_iterator))
    
    root = Node(root_value)
    queue = [(root, root_num_children)]
    
    while queue:
        parent_node, children_left_to_process_for_parent = queue.pop(0)
        
        for _ in range(children_left_to_process_for_parent):
            child_value = next(data_iterator)  # Always consume child's value
            child_num_grandchildren = int(next(data_iterator))  # Always consume child's children count
            
            if child_value == '#':
                child_node = None
            else:
                child_node = Node(child_value)
            
            parent_node.children.append(child_node)
            queue.append((child_node, child_num_grandchildren))
    
    return root

def str(s):
    return str(s)

def main():
    serialize_nary_tree(Node(1, [Node(3), Node(2), Node(4)]))

if __name__ == "__main__":
    main()