def merge_intervals(intervals):
    if not intervals:
        return []

    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]

    for current in intervals[1:]:
        last = merged[-1]
        if current[0] <= last[1]:
            merged[-1] = [last[0], max(last[1], current[1])]
        else:
            merged.append(current)

    return merged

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
                            return False
                    if dfs(board, row, col):
                        return True
        return True

    return solve_util(board)

intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
print(merge_intervals(intervals))