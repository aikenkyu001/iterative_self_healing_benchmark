import heapq
import json

def prim_mst(graph):
    if not graph:
        return json.dumps(0)
    start_node = list(graph.keys())[0]
    mst_weight = 0
    visited = set()
    min_heap = []

    visited.add(start_node)

    if start_node in graph:
        for edge in graph[start_node]:
            neighbor = edge[0]
            weight = edge[1]
            heapq.heappush(min_heap, (weight, start_node, neighbor))

    while min_heap:
        weight, u, v = heapq.heappop(min_heap)
        if v not in visited:
            visited.add(v)
            mst_weight += weight
            if v in graph:
                for neighbor_edge in graph[v]:
                    neighbor = neighbor_edge[0]
                    edge_weight = neighbor_edge[1]
                    if neighbor not in visited:
                        heapq.heappush(min_heap, (edge_weight, v, neighbor))

    if len(visited) != len(graph):
        return json.dumps(0)
    return json.dumps(mst_weight)