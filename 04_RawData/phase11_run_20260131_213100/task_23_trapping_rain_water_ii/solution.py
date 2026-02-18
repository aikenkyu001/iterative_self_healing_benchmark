import heapq
import json

def trapping_rain_water_ii(height_map):
    rows = len(height_map)
    if rows == 0:
        return json.dumps(0)
    cols = len(height_map[0])
    if cols == 0:
        return json.dumps(0)

    visited = [[False] * cols for _ in range(rows)]
    min_heap = []

    # Add border cells to min-heap
    for r in range(rows):
        for c in range(cols):
            if r == 0 or r == rows - 1 or c == 0 or c == cols - 1:
                heapq.heappush(min_heap, (height_map[r][c], r, c))
                visited[r][c] = True

    water = 0
    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    while min_heap:
        height, r, c = heapq.heappop(min_heap)

        for dr, dc in dirs:
            nr, nc = r + dr, c + dc

            if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                visited[nr][nc] = True
                water += max(0, height - height_map[nr][nc])
                if height < height_map[nr][nc]:
                    heapq.heappush(min_heap, (height_map[nr][nc], nr, nc))
                else:
                    heapq.heappush(min_heap, (height, nr, nc))

    return json.dumps(water)