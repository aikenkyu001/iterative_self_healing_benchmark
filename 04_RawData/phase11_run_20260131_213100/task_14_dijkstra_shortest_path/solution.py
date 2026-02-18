import heapq
import json

def dijkstra_shortest_path(num_nodes, edges, start_node):
    graph = [[float('inf')] * num_nodes for _ in range(num_nodes)]
    for i in range(num_nodes):
        graph[i][i] = 0

    for edge in edges:
        u = edge[0]
        v = edge[1]
        w = edge[2]
        graph[u][v] = w

    distances = [float('inf')] * num_nodes
    distances[start_node] = 0
    visited = [False] * num_nodes

    for _ in range(num_nodes):
        min_dist = float('inf')
        min_node = -1

        for v in range(num_nodes):
            if not visited[v] and distances[v] <= min_dist:
                min_dist = distances[v]
                min_node = v

        if min_node == -1:
            return json.dumps(None)

        visited[min_node] = True

        for v in range(num_nodes):
            if not visited[v] and graph[min_node][v] != float('inf') and distances[v] > distances[min_node] + graph[min_node][v]:
                distances[v] = distances[min_node] + graph[min_node][v]

    return json.dumps(distances)