import json
import collections

class Node:
    def __init__(self, value=None, children=None):
        self.value = value
        self.children = children if children is not None else []

def serialize_nary_tree(root: 'Node') -> str:
    if root is None:
        return json.dumps([])
    
    queue = collections.deque([root])
    result = []
    
    while queue:
        node = queue.popleft()
        
        if node is None:
            result.append('#')
            result.append(0)
            continue
        
        result.append(node.value)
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
        next(data_iterator) # Consume the '0' for its children count
        return None
    
    root_num_children = next(data_iterator)
    root = Node(root_value)
    
    queue = collections.deque([(root, root_num_children)])
    
    while queue:
        parent_node, children_left_to_process_for_parent = queue.popleft()
        
        for _ in range(children_left_to_process_for_parent):
            child_value = next(data_iterator)
            child_num_grandchildren = next(data_iterator)
            
            if child_value == '#':
                child_node = None
            else:
                child_node = Node(child_value)
                queue.append((child_node, child_num_grandchildren))
            
            parent_node.children.append(child_node)
    
    return root