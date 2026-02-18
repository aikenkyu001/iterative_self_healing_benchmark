import collections
import json

def labyrinth_pathfinder(labyrinth, start, end):
    rows = len(labyrinth)
    cols = len(labyrinth[0])
    
    if isinstance(start, tuple) and isinstance(end, tuple):
        start = tuple(map(int, start))
        end = tuple(map(int, end))
        
        if (start[0] < 0 or start[0] >= rows or 
            start[1] < 0 or start[1] >= cols or 
            end[0] < 0 or end[0] >= rows or 
            end[1] < 0 or end[1] >= cols):
            return json.dumps(False)
        
        if labyrinth[start[0]][start[1]] == 1 or labyrinth[end[0]][end[1]] == 1:
            return json.dumps(False)
    else:
        return json.dumps(False)

    queue = collections.deque([start])
    visited = set([start])

    while queue:
        current = queue.popleft()
        
        if current == end:
            return json.dumps(True)
        
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        for direction in directions:
            neighbor_row, neighbor_col = current[0] + direction[0], current[1] + direction[1]
            
            if (0 <= neighbor_row < rows and 
                0 <= neighbor_col < cols and 
                labyrinth[neighbor_row][neighbor_col] == 0 and 
                (neighbor_row, neighbor_col) not in visited):
                queue.append((neighbor_row, neighbor_col))
                visited.add((neighbor_row, neighbor_col))

    return json.dumps(False)