import copy
import json

def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return (r, c)
    return None

def is_valid(board, num, pos):
    row, col = pos
    for c_idx in range(9):
        if board[row][c_idx] == num:
            return False
    for r_idx in range(9):
        if board[r_idx][col] == num:
            return False
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for r_idx in range(start_row, start_row + 3):
        for c_idx in range(start_col, start_col + 3):
            if board[r_idx][c_idx] == num:
                return False
    return True

def solve_recursive(board):
    find_result = find_empty(board)
    if find_result is None:
        return board
    row, col = find_result
    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            new_board = copy.deepcopy(board)
            new_board[row][col] = num
            result = solve_recursive(new_board)
            if result is not None:
                return result
    return None

def solve_sudoku(board):
    copied_board = copy.deepcopy(board)
    solved_board = solve_recursive(copied_board)
    if solved_board is not None:
        return json.dumps(solved_board)
    else:
        return json.dumps(None)