import json

def labyrinth_pathfinder(labyrinth, start, end):
    """
    Finds if a path exists in a 2D labyrinth from start to end using DFS.
    Labyrinth: 0 for path, 1 for wall.
    Returns a JSON string of True or False.
    """
    rows = len(labyrinth)
    if not rows:
        return json.dumps(False)
    
    cols = len(labyrinth[0])
    if not cols:
        return json.dumps(False)

    end_tuple = tuple(end)
    
    # visited set to keep track of visited cells
    visited = [[False for _ in range(cols)] for _ in range(rows)]
    
    # DFS function
    def dfs(r, c):
        if not (0 <= r < rows and 0 <= c < cols and labyrinth[r][c] == 0 and not visited[r][c]):
            return False
        
        if (r, c) == end_tuple:
            return True
        
        visited[r][c] = True
        
        # Explore neighbors (up, down, left, right)
        if dfs(r + 1, c): return True
        if dfs(r - 1, c): return True
        if dfs(r, c + 1): return True
        if dfs(r, c - 1): return True
        
        return False
        
    result = dfs(start[0], start[1])
    return json.dumps(result)
