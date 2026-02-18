import json
from collections import defaultdict, deque

def verify_topological_sort(graph, order):
    node_to_pos = {}
    for i, node in enumerate(order):
        node_to_pos[node] = i

    all_nodes_in_graph = set()
    for u in range(len(graph)):
        all_nodes_in_graph.add(u)
        for v in graph[u]:
            all_nodes_in_graph.add(v)

    if len(order) != len(all_nodes_in_graph):
        return json.dumps(False)

    for node in order:
        if node not in all_nodes_in_graph:
            return json.dumps(False)

    for u in range(len(graph)):
        if u in node_to_pos:
            for v in graph[u]:
                if v in node_to_pos and node_to_pos[u] > node_to_pos[v]:
                    return json.dumps(False)
    return json.dumps(True)