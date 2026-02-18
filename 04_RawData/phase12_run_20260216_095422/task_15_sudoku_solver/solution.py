import copy
import json

def find_empty(board: list[list[int]]) -> tuple[int, int] | None:
    """
    Finds the first empty cell (represented by 0) in the Sudoku board.

    Args:
        board: A 9x9 list of lists representing the Sudoku board.

    Returns:
        A tuple (row, col) representing the coordinates of the first empty cell,
        or None if no empty cells are found.
    """
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return (r, c)
    return None

def is_valid(board: list[list[int]], num: int, pos: tuple[int, int]) -> bool:
    """
    Checks if placing a number at a given position is valid according to Sudoku rules.

    Args:
        board: The Sudoku board.
        num: The number to be placed.
        pos: The position (row, col) where the number is to be placed.

    Returns:
        True if the placement is valid, False otherwise.
    """
    row, col = pos

    # Check row
    for c_idx in range(9):
        if board[row][c_idx] == num:
            return False

    # Check column
    for r_idx in range(9):
        if board[r_idx][col] == num:
            return False

    # Check 3x3 box
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for r_idx in range(start_row, start_row + 3):
        for c_idx in range(start_col, start_col + 3):
            if board[r_idx][c_idx] == num:
                return False

    return True

def solve_recursive(board: list[list[int]]) -> list[list[int]] | None:
    """
    Recursively solves the Sudoku board using backtracking.

    Args:
        board: The current state of the Sudoku board.

    Returns:
        The solved board if a solution is found, or None if this path leads to a dead end.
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
    Solves the Sudoku board and returns the solution as a JSON string.

    Args:
        board: The initial Sudoku board.

    Returns:
        A JSON string representing the solved board, or "null" if unsolvable.
    """
    copied_board = copy.deepcopy(board)
    solved_board = solve_recursive(copied_board)
    if solved_board is not None:
        return json.dumps(solved_board)
    else:
        return json.dumps(None)