import json
from collections import deque

class Node:
    def __init__(self, value=None, children=None):
        self.value = value
        self.children = children if children else []
        
def serialize_nary_tree(root: 'Node') -> str:
    if root is None:
        return json.dumps([])
    
queue = collections.deque([[root, len(root.children)] if root else [None]])
    result = []
    while queue:
        node, num_children = queue.popleft()
        if node is not None:
            result.append(node.value)
            result.append(len(node.children))
            for child in node.children:
                queue.append([child, len(child.children)])
    return json.dumps(result)
    
def deserialize_nary_tree(data):
    if not data:
        return None
        
queue = collections.deque()
    data_iterator = iter(json.loads(data))
    root_value, root_num_children = next(data_iterator), next(data_iterator)
    
if root_value == '#':
        return None
    
root = Node(root_value)
queue.append([root, root_num_children])
    
while queue:
        parent_node, children_left_to_process_for_parent = queue.popleft()
        for _ in range(children_left_to_process_for_parent):
            child_value = next(data_iterator)
            if child_value == '#':
                child_node = None
            else:
                child_num_grandchildren = next(data_iterator)
                child_node = Node(child_value)
                queue.append([child_node, child_num_grandchildren])
            parent_node.children.append(child_node)
    return root