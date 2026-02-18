import copy
import json

def verify_topological_sort(graph, order):
    """
    Verifies if a given list of nodes is a valid topological sort of a directed graph.

    Args:
      graph: A list of lists representing the adjacency list of the graph.  graph[i] is a list of nodes that node i points to.
      order: A list of nodes representing the proposed topological sort order.

    Returns:
      A JSON boolean value (true/false) indicating whether the order is a valid topological sort.
    """
    num_nodes = len(graph)
    order_set = set(order)
    nodes_in_graph = set(range(num_nodes))
    missing_nodes = nodes_in_graph - order_set
    extra_nodes = order_set - nodes_in_graph

    if missing_nodes:
        return json.dumps(False)
    if extra_nodes:
        return json.dumps(False)

    valid_order_p = True
    for i in range(len(order)):
        current_node = order[i]
        for neighbor in graph[current_node]:
            try:
                neighbor_index = order.index(neighbor)
            except ValueError:
                return json.dumps(False)
            if i > neighbor_index:
                valid_order_p = False
                break
        if not valid_order_p:
            break

    return json.dumps(valid_order_p)