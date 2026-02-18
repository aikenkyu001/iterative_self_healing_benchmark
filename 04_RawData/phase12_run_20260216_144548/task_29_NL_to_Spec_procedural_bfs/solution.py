import json
from collections import deque

def procedural_bfs(graph: dict, start_node: any) -> str:
    if start_node not in graph and len(graph) > 0:
        return json.dumps([]) # Return empty if start_node is not in graph but graph is not empty

    # Initialization
    visited = set()
    queue = deque()
    result = []

    if start_node in graph: # Only proceed if start_node is valid
        # Add the start_node to the queue and visited set
        queue.append(start_node)
        visited.add(start_node)

        # Traversal
        while queue:
            current_node = queue.popleft()
            result.append(current_node)

            for neighbor in graph.get(current_node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
    
    return json.dumps(result)