import json
import heapq

def prim_mst(graph):
    """
    Finds the total weight of the Minimum Spanning Tree (MST) of a graph
    using Prim's algorithm.
    Graph is an adjacency list where graph[u] = [[v1, w1], [v2, w2], ...]
    """
    if not graph:
        return json.dumps(0)

    # Pick an arbitrary starting node (e.g., node 0)
    start_node = list(graph.keys())[0] if graph else None
    if start_node is None:
        return json.dumps(0)

    mst_weight = 0
    visited = {str(start_node)}
    
    # Priority queue stores (weight, neighbor_node)
    # Start with edges from the start_node, ensuring consistent string typing for nodes
    min_heap = []
    if str(start_node) in graph:
        for neighbor, weight in graph[str(start_node)]:
            heapq.heappush(min_heap, (weight, str(start_node), str(neighbor)))

    while min_heap:
        weight, u, v = heapq.heappop(min_heap)
        
        # If 'v' is already in MST, skip this edge
        if v in visited:
            continue
            
        # Add 'v' to MST
        visited.add(v)
        mst_weight += weight
        
        # Add all edges from 'v' to the priority queue
        if v in graph:
            for neighbor, edge_weight in graph[v]:
                if str(neighbor) not in visited:
                    heapq.heappush(min_heap, (edge_weight, v, str(neighbor)))
                    
    # Check if all nodes are visited (graph might be disconnected)
    num_nodes_in_graph = len(graph.keys())
    if len(visited) != num_nodes_in_graph:
        return json.dumps(0)

    return json.dumps(mst_weight)
