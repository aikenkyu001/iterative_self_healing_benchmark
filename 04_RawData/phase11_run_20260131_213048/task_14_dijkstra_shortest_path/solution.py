import heapq
import json

def dijkstra_shortest_path(num_nodes, edges, start_node):
    graph = [[float('inf') for _ in range(num_nodes)] for _ in range(num_nodes)]
    for i in range(num_nodes):
        graph[i][i] = 0
    
    for edge in edges:
        u, v, w = edge
        graph[u][v] = w
    
    distances = [float('inf')] * num_nodes
    distances[start_node] = 0
    visited = [False] * num_nodes
    
    priority_queue = [(0, start_node)]
    
    while priority_queue:
        min_dist, min_node = heapq.heappop(priority_queue)
        
        if min_node == -1:
            return json.dumps([])
        
        if distances[min_node] < min_dist:
            continue
        
        visited[min_node] = True
        
        for v in range(num_nodes):
            if not visited[v] and graph[min_node][v] != float('inf') and distances[v] > min_dist + graph[min_node][v]:
                distances[v] = min_dist + graph[min_node][v]
                heapq.heappush(priority_queue, (distances[v], v))
    
    return json.dumps(distances)