import heapq
import json

def trapping_rain_water_ii(height_map):
    rows = len(height_map)
    if not rows:
        return json.dumps(0)

    cols = len(height_map[0])
    if not cols:
        return json.dumps(0)

    visited = [[False for _ in range(cols)] for _ in range(rows)]
    min_heap = []

    # Add border cells to min-heap
    for r in range(rows):
        for c in range(cols):
            if (r == 0 or r == rows - 1) or (c == 0 or c == cols - 1):
                heapq.heappush(min_heap, [height_map[r][c], r, c])
                visited[r][c] = True

    water = 0
    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]  # R, L, D, U

    while min_heap:
        current = heapq.heappop(min_heap)
        h, r, c = current[0], current[1], current[2]

        for dir in dirs:
            nr, nc = r + dir[0], c + dir[1]
            if (0 <= nr < rows) and (0 <= nc < cols) and not visited[nr][nc]:
                visited[nr][nc] = True
                water += max(0, h - height_map[nr][nc])
                if height_map[nr][nc] >= h:
                    heapq.heappush(min_heap, [height_map[nr][nc], nr, nc])
                else:
                    heapq.heappush(min_heap, [h, nr, nc])

    return json.dumps(water)