import json
import collections

class Node:
    def __init__(self, value=None, children=None):
        self.value = value
        self.children = children if children is not None else []

def serialize_nary_tree(root: 'Node') -> str:
    """
    Serializes an N-ary tree into a JSON string.
    """
    if root is None:
        return json.dumps([])

    queue = collections.deque([root])
    result = []

    while queue:
        node = queue.popleft()

        if node is None:
            result.append('#')
            result.append(0)
        else:
            result.append(node.value)
            result.append(len(node.children))
            for child in node.children:
                queue.append(child)

    return json.dumps(result)


def deserialize_nary_tree(data: list) -> 'Node':
    """
    Deserializes a N-ary tree from a list representation.
    """
    if not data:
        return None

    data_iterator = iter(data)

    try:
        root_value = next(data_iterator)
        if root_value == '#':
            next(data_iterator) # Consume the num_children for the null root
            return None
        root_num_children = next(data_iterator)
    except StopIteration:
        return None

    root = Node(root_value)
    queue = collections.deque([(root, root_num_children)])

    while queue:
        parent_node, children_left_to_process_for_parent = queue.popleft()

        for _ in range(children_left_to_process_for_parent):
            try:
                child_value = next(data_iterator)
                child_num_grandchildren = next(data_iterator)
            except StopIteration:
                break

            if child_value == '#':
                child_node = None
            else:
                child_node = Node(child_value)
                queue.append((child_node, child_num_grandchildren))

            parent_node.children.append(child_node)

    return root