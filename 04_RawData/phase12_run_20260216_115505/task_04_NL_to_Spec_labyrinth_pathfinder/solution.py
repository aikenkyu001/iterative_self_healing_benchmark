import collections
import copy

def labyrinth_pathfinder(labyrinth, start, end):
    # Initial Checks
    rows, cols = len(labyrinth), len(labyrinth[0])
    start = tuple(start)
    end = tuple(end)

    if (start[0] < 0 or start[0] >= rows or start[1] < 0 or start[1] >= cols or 
        labyrinth[start[0]][start[1]] == 1 or 
        end[0] < 0 or end[0] >= rows or end[1] < 0 or end[1] >= cols or 
        labyrinth[end[0]][end[1]] == 1):
        return False

    # BFS Setup
    queue = collections.deque([start])
    visited = set([start])

    # BFS Loop
    while queue:
        current = queue.popleft()
        if current == end:
            return True

        # Explore Neighbors
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        for direction in directions:
            neighbor_row, neighbor_col = current[0] + direction[0], current[1] + direction[1]
            if (0 <= neighbor_row < rows and 0 <= neighbor_col < cols and 
                labyrinth[neighbor_row][neighbor_col] == 0 and 
                (neighbor_row, neighbor_col) not in visited):
                new_visited = copy.deepcopy(visited)
                new_visited.add((neighbor_row, neighbor_col))
                queue.append((neighbor_row, neighbor_col))
                if is_path(labyrinth, (neighbor_row, neighbor_col), end):
                    return True

    # No Path Found
    return False

def is_path(labyrinth, current, end):
    if current == end:
        return True
    rows, cols = len(labyrinth), len(labyrinth[0])
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    for direction in directions:
        neighbor_row, neighbor_col = current[0] + direction[0], current[1] + direction[1]
        if (0 <= neighbor_row < rows and 0 <= neighbor_col < cols and 
            labyrinth[neighbor_row][neighbor_col] == 0):
            if is_path(labyrinth, (neighbor_row, neighbor_col), end):
                return True
    return False