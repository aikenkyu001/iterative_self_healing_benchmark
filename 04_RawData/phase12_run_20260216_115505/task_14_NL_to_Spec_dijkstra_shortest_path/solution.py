import heapq
import math

def dijkstra_shortest_path(num_nodes: int, edges: list[list[int]], start_node: int) -> list[int]:
    # Build Adjacency List
    adj_list = [[] for _ in range(num_nodes)]
    for u, v, w in edges:
        adj_list[u].append((v, w))

    # Initialize Distances
    distances = [math.inf] * num_nodes
    distances[start_node] = 0

    # Initialize Min-Heap (Priority Queue)
    min_heap = []
    heapq.heappush(min_heap, (0, start_node))

    # Dijkstra's Algorithm Loop
    while min_heap:
        current_distance, current_node = heapq.heappop(min_heap)
        if current_distance > distances[current_node]:
            continue
        for neighbor, weight in adj_list[current_node]:
            distance_through_current = current_distance + weight
            if distance_through_current < distances[neighbor]:
                distances[neighbor] = distance_through_current
                heapq.heappush(min_heap, (distance_through_current, neighbor))

    return distances