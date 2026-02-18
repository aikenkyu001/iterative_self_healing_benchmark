import copy
import json

def find_empty(board: list[list[int]]) -> tuple[int, int] | None:
    """
    Find the first empty cell in the Sudoku board.

    Args:
    board (list[list[int]]): The Sudoku board.

    Returns:
    tuple[int, int] | None: The position of the first empty cell, or None if no empty cells.
    """
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return (r, c)
    return None

def is_valid(board: list[list[int]], num: int, pos: tuple[int, int]) -> bool:
    """
    Check if a number can be safely placed at a given position.

    Args:
    board (list[list[int]]): The Sudoku board.
    num (int): The number to be placed.
    pos (tuple[int, int]): The position to place the number.

    Returns:
    bool: True if the number can be safely placed, False otherwise.
    """
    row, col = pos
    # Check Row
    for c_idx in range(9):
        if board[row][c_idx] == num:
            return False
    # Check Column
    for r_idx in range(9):
        if board[r_idx][col] == num:
            return False
    # Check 3x3 Box
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for r_idx in range(start_row, start_row + 3):
        for c_idx in range(start_col, start_col + 3):
            if board[r_idx][c_idx] == num:
                return False
    return True

def solve_recursive(board: list[list[int]]) -> list[list[int]] | None:
    """
    Solve the Sudoku board using backtracking.

    Args:
    board (list[list[int]]): The Sudoku board.

    Returns:
    list[list[int]] | None: The solved board, or None if no solution is found.
    """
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

def solve_sudoku(board: list[list[int]]) -> str:
    """
    Solve the Sudoku board and return the solution as a JSON string.

    Args:
    board (list[list[int]]): The Sudoku board.

    Returns:
    str: The solved board as a JSON string, or "null" if unsolvable.
    """
    copied_board = copy.deepcopy(board)
    solved_board = solve_recursive(copied_board)
    if solved_board is not None:
        return json.dumps(solved_board)
    else:
        return json.dumps(None)