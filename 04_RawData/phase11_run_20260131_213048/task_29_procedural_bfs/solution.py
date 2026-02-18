import json
from collections import deque

def procedural_bfs(graph, start_node):
    nodes = list(graph.keys())
    if not any(node == start_node for node in nodes):
        return json.dumps([])
    
    visited = set()
    queue = deque([start_node])
    result = []

    while queue:
        current_node = queue.popleft()
        if current_node not in visited:
            result.append(current_node)
            visited.add(current_node)

            neighbors = graph.get(current_node, [])
            for neighbor in neighbors:
                if neighbor not in visited:
                    queue.append(neighbor)
    
    return json.dumps(result)