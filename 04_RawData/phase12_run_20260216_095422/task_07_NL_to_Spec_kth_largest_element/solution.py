def solve_sudoku(board):
    def is_valid(board, row, col, num):
        for i in range(9):
            if board[row][i] == str(num):
                return False
            if board[i][col] == str(num):
                return False
            if board[3 * (row // 3) + i // 1][3 * (col // 1) + i % 1] == str(num):
                return False
        return True

    def solve():
        for row in range(9):
            for col in range(9):
                if board[row][col] == '.':
                    for num in range(1, 10):
                        if is_valid(board, row, col, num):
                            board[row][col] = str(num)
                            if solve():
                                return True
                            else:
                                board[row][col] = '.'
                    return False
        return True

    solve()
    return board

def find_kth_largest(nums, k):
    """Finds the Kth largest element in a list of numbers."""
    sorted_nums = sorted(nums, reverse=True)
    return float(sorted_nums[k-1])