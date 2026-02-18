import heapq
import json

def labyrinth_pathfinder(labyrinth, start, end):
    if not labyrinth:
        return json.dumps(False)
    if not labyrinth[0]:
        return json.dumps(False)

    rows = len(labyrinth)
    cols = len(labyrinth[0])
    visited = [[False for _ in range(cols)] for _ in range(rows)]

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or labyrinth[r][c] == 1 or visited[r][c]:
            return False
        if r == end[0] and c == end[1]:
            return True
        visited[r][c] = True
        return dfs(r + 1, c) or dfs(r - 1, c) or dfs(r, c + 1) or dfs(r, c - 1)

    return json.dumps(dfs(start[0], start[1]))