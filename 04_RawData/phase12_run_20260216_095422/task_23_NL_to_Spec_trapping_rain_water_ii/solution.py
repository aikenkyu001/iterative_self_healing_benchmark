import heapq
import json

def trapping_rain_water_ii(height_map):
    """
    Calculates the amount of trapped rain water in a 2D height map using a min-heap based BFS approach.

    Args:
        height_map: A 2D list of integers representing the height map.

    Returns:
        The total amount of trapped rain water.
    """
    if not height_map or not height_map[0]:
        return 0

    rows = len(height_map)
    cols = len(height_map[0])

    if rows < 3 or cols < 3:
        return 0

    total_water_trapped = 0
    min_heap = []
    visited = [[False for _ in range(cols)] for _ in range(rows)]

    # Add border cells to min-heap
    for r in range(rows):
        for c in range(cols):
            if (r == 0 or r == rows - 1 or c == 0 or c == cols - 1) and not visited[r][c]:
                visited[r][c] = True
                heapq.heappush(min_heap, (height_map[r][c], r, c))

    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    while min_heap:
        current_height, r, c = heapq.heappop(min_heap)

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                visited[nr][nc] = True
                neighbor_height = height_map[nr][nc]
                water_trapped_at_neighbor = max(0, current_height - neighbor_height)
                total_water_trapped += water_trapped_at_neighbor
                new_boundary_height = max(current_height, neighbor_height)
                heapq.heappush(min_heap, (new_boundary_height, nr, nc))

    return total_water_trapped