import json
from collections import deque

def procedural_bfs(graph, start_node):
    """
    Performs a breadth-first search on a graph.

    Args:
        graph (dict): A dictionary representing the graph, where keys are nodes
                      and values are lists of their neighbors.
        start_node: The node to start the search from.

    Returns:
        str: A JSON string representing the nodes visited in BFS order.
    """
    nodes = list(graph.keys())
    if not start_node in nodes:
        return json.dumps([])

    visited = []
    queue = deque()
    result = []

    queue.append(start_node)
    visited.append(start_node)

    while queue:
        current_node = queue.popleft()
        result.append(current_node)

        neighbors = graph.get(current_node, [])
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(neighbor)

    return json.dumps(result)