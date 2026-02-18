import json

def verify_topological_sort(graph, order):
    """
    Verifies if a proposed order is a valid topological sort of a DAG.
    """
    node_to_pos = {node: i for i, node in enumerate(order)}
    
    # Check if all nodes in graph are present in order
    # And if order length matches expected number of unique nodes in graph
    num_unique_nodes_in_graph = 0
    for u_neighbors in graph:
        num_unique_nodes_in_graph = max(num_unique_nodes_in_graph, max(u_neighbors) + 1 if u_neighbors else 0)
    # This check needs to be more robust, should count actual unique nodes
    all_nodes_in_graph = set(range(len(graph))) # Assuming nodes are 0-indexed up to len(graph)-1

    # Simple check: every node must appear exactly once
    if len(order) != len(all_nodes_in_graph):
        return json.dumps(False)
    
    # Check if all nodes are in node_to_pos
    if len(node_to_pos) != len(order): # Duplicate nodes in order
        return json.dumps(False)

    for u in all_nodes_in_graph:
        if u not in node_to_pos:
            return json.dumps(False) # A node from graph is missing in order

    for u, neighbors in enumerate(graph):
        if u not in node_to_pos: # If u is an isolated node not in graph representation, this will be fine
            continue

        for v in neighbors:
            if v not in node_to_pos: # v is in graph but not in order
                return json.dumps(False)
            if node_to_pos[u] > node_to_pos[v]:
                return json.dumps(False) # u comes after v, but edge u -> v exists

    return json.dumps(True)
