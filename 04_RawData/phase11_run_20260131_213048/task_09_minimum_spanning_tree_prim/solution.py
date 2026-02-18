import json
import heapq

def prim_mst(graph):
    if not graph:
        return json.dumps(0)
    start_node = list(graph.keys())[0]
    mst_weight = 0
    visited = set()
    min_heap = []
    
    visited.add(start_node)

    for edge in graph[start_node].values():
        neighbor, weight = edge['neighbor'], edge['weight']
        heapq.heappush(min_heap, (weight, start_node, neighbor))

    while min_heap:
        edge_info = heapq.heappop(min_heap)
        weight, u, v = edge_info
        if v not in visited:
            visited.add(v)
            mst_weight += weight
            for neighbor_edge in graph[v].values():
                neighbor, edge_weight = neighbor_edge['neighbor'], neighbor_edge['weight']
                if neighbor not in visited:
                    heapq.heappush(min_heap, (edge_weight, v, neighbor))

    if len(visited) != len(graph):
        return json.dumps(0)
    return json.dumps(mst_weight)