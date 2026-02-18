import heapq
import json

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
        if not (node in all_nodes_in_graph):
            return json.dumps(False)

    for u in range(len(graph)):
        if u in node_to_pos:
            u_pos = node_to_pos[u]
            for v in graph[u]:
                if v not in node_to_pos:
                    continue
                v_pos = node_to_pos[v]
                if u_pos > v_pos:
                    return json.dumps(False)

    return json.dumps(True)