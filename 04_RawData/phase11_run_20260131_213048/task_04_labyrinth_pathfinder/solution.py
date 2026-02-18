import json
from heapq import heappush, heappop

def labyrinth_pathfinder(labyrinth, start, end):
    if not labyrinth:
        return json.dumps(False)
    if not labyrinth[0]:
        return json.dumps(False)

    rows = len(labyrinth)
    cols = len(labyrinth[0])
    visited = [[False for _ in range(cols)] for _ in range(rows)]

    def dfs(r, c):
        if (r < 0 or r >= rows or c < 0 or c >= cols or labyrinth[r][c] == 1 or visited[r][c]):
            return False
        if (r == end[0] and c == end[1]):
            return True
        visited[r][c] = True
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols):
                heappush(heap, (nr, nc))
        return any(dfs(nr, nc) for nr, nc in [(r+dr,c+dc) for dr,dc in [(-1, 0), (1, 0), (0, -1), (0, 1)] if (0 <= r+dr < rows and 0 <= c+dc < cols)])

    heap = []
    heappush(heap, (start[0], start[1]))
    return json.dumps(any(dfs(r, c) for r, c in [(start[0], start[1])]))