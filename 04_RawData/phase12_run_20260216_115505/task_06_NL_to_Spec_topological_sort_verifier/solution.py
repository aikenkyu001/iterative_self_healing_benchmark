def verify_topological_sort(graph, order):
    def is_safe(graph, order, i, visited):
        if visited[i]:
            return False
        if order[i] in graph:
            for neighbor in graph[order[i]]:
                if not is_safe(graph, order, neighbor, visited):
                    return False
        visited[i] = True
        return True

    visited = [False] * len(order)
    for i in range(len(order)):
        if not is_safe(graph, order, i, visited):
            return False
    return True

def solve(board):
    rows = len(board)
    cols = len(board[0])
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]

    def is_valid(board, row, col):
        return 0 <= row < rows and 0 <= col < cols and board[row][col] == 0

    def dfs(board, row, col):
        if board[row][col] == -1:
            return False
        board[row][col] = -1
        for dr, dc in directions:
            nr, nc = row + dr, col + dc
            if is_valid(board, nr, nc):
                if not dfs(board, nr, nc):
                    return False
        return True

    def solve_util(board):
        for row in range(rows):
            for col in range(cols):
                if board[row][col] == 0:
                    for dr, dc in directions:
                        nr, nc = row + dr, col + dc
                        if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == 0:
                            board[row][col] = -1
                            if not dfs(board, nr, nc):
                                board[row][col] = 0
                                return False
                            board[row][col] = 0
                            return True
                    board[row][col] = -1
                    if not dfs(board, row, col):
                        board[row][col] = 0
                        return False
                    board[row][col] = 0
                    return True
        return True

    return solve_util(board)

# Test the function
graph = [[1, 2], [3], [3], []]
order = [1, 0, 2, 3]
print(verify_topological_sort(graph, order))  # Expected output: False