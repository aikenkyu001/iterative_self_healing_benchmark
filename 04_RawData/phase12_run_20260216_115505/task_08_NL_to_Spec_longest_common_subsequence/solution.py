def longest_common_subsequence(text1, text2):
    rows = len(text1) + 1
    cols = len(text2) + 1
    dp = [[0] * cols for _ in range(rows)]

    for i in range(1, rows):
        for j in range(1, cols):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[-1][-1]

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

# Test the functions
text1 = 'abcde'
text2 = 'ace'
print(longest_common_subsequence(text1, text2))  # Output: 3