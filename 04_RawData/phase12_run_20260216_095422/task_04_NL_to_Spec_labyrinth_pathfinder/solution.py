import collections
import json

def labyrinth_pathfinder(labyrinth, start, end):
    """
    Finds a path from start to end in a labyrinth using Breadth-First Search.

    Args:
        labyrinth: A 2D list representing the labyrinth. 0 represents a path, 1 represents a wall.
        start: A list representing the starting coordinates [row, col].
        end: A list representing the ending coordinates [row, col].

    Returns:
        "true" if a path exists, "false" otherwise, as a JSON string.
    """
    if not labyrinth:
        return json.dumps(False)

    rows = len(labyrinth)
    cols = len(labyrinth[0])

    start = tuple(start)
    end = tuple(end)

    if not (0 <= start[0] < rows and 0 <= start[1] < cols and labyrinth[start[0]][start[1]] == 0):
        return json.dumps(False)
    if not (0 <= end[0] < rows and 0 <= end[1] < cols and labyrinth[end[0]][end[1]] == 0):
        return json.dumps(False)

    queue = collections.deque([start])
    visited = {start}

    while queue:
        current = queue.popleft()

        if current == end:
            return json.dumps(True)

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        for dr, dc in directions:
            neighbor_row = current[0] + dr
            neighbor_col = current[1] + dc
            neighbor = (neighbor_row, neighbor_col)

            if (0 <= neighbor[0] < rows and
                0 <= neighbor[1] < cols and
                labyrinth[neighbor[0]][neighbor_col] == 0 and
                neighbor not in visited):

                visited.add(neighbor)
                queue.append(neighbor)

    return json.dumps(False)