import copy
import json
from typing import List, Tuple, Optional

def find_empty(board: List[List[int]]) -> Tuple[int, int] or None:
    """
    Finds the first empty cell (represented by 0) on the board.

    Args:
        board: A 9x9 list of lists representing the Sudoku board.

    Returns:
        A tuple (row, col) representing the coordinates of the first empty cell,
        or None if no empty cells are found.
    """
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None

def is_valid(board: List[List[int]], num: int, pos: Tuple[int, int]) -> bool:
    """
    Checks if placing 'num' at 'pos' (row, col) is valid according to Sudoku rules.

    Args:
        board: The Sudoku board.
        num: The number to be placed.
        pos: The position (row, col) to place the number.

    Returns:
        True if the placement is valid, False otherwise.
    """
    row, col = pos

    # Check row
    for i in range(9):
        if board[row][i] == num and i != col:
            return False

    # Check column
    for i in range(9):
        if board[i][col] == num and i != row:
            return False

    # Check 3x3 box
    box_x = (col // 3) * 3
    box_y = (row // 3) * 3

    for i in range(box_y, box_y + 3):
        for j in range(box_x, box_x + 3):
            if board[i][j] == num and (i, j) != pos:
                return False

    return True

def solve_recursive(board: List[List[int]]) -> List[List[int]] or None:
    """
    Recursive backtracking solver for Sudoku.

    Args:
        board: The Sudoku board.

    Returns:
        The solved board if a solution is found, None otherwise.
    """
    find_result = find_empty(board)

    if find_result is None:
        return board

    row, col = find_result

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            result = solve_recursive(board)

            if result is not None:
                return result

            board[row][col] = 0

    return None

def solve_sudoku(board: List[List[int]]) -> str:
    """
    Solves a Sudoku puzzle.

    Args:
        board: A 9x9 list of lists representing the Sudoku board.

    Returns:
        A JSON string representing the solved Sudoku board.
        If no solution is found, returns "null".
    """
    copied_board = copy.deepcopy(board)
    solved_board = solve_recursive(copied_board)
    if solved_board:
        return json.dumps(solved_board)
    else:
        return json.dumps(None)