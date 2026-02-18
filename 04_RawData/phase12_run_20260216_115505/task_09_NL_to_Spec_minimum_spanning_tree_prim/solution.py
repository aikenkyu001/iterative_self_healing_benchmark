import heapq
import json
import math

def prim_mst(graph):
    if not graph:
        return json.dumps(0)

    all_nodes = set(graph.keys())
    start_node = list(graph.keys())[0]
    mst_weight = 0
    visited = set()
    min_heap = []

    visited.add(start_node)
    for edge_list in graph[start_node]:
        neighbor = edge_list[0]
        weight = edge_list[1]
        heapq.heappush(min_heap, (weight, start_node, neighbor))

    while min_heap:
        weight, u, v = heapq.heappop(min_heap)
        if v not in visited:
            visited.add(v)
            mst_weight += weight
            for next_edge_list in graph[v]:
                next_neighbor = next_edge_list[0]
                next_weight = next_edge_list[1]
                if next_neighbor not in visited:
                    heapq.heappush(min_heap, (next_weight, v, next_neighbor))

    if visited != all_nodes:
        return json.dumps(0)
    else:
        return json.dumps(mst_weight)