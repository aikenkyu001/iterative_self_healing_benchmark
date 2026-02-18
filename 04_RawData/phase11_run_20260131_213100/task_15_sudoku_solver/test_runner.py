import json
import sys

try:
    from solution import solve_sudoku
except ImportError:
    def solve_sudoku(board):
        print("FAILURE: Function 'solve_sudoku' not found.", file=sys.stderr)
        return json.dumps([]) # Return empty list for consistency

def is_valid_sudoku_solution(original_board, solved_board):
    # 1. Check if the solved_board is 9x9
    if not isinstance(solved_board, list) or len(solved_board) != 9:
        return False
    for row in solved_board:
        if not isinstance(row, list) or len(row) != 9:
            return False

    # 2. Check if all cells are filled (no zeros)
    for r in range(9):
        for c in range(9):
            if solved_board[r][c] == 0:
                return False

    # 3. Check Sudoku rules (rows, columns, 3x3 boxes)
    for i in range(9):
        # Check row i
        row_numbers = set()
        for c in range(9):
            if solved_board[i][c] in row_numbers:
                return False
            row_numbers.add(solved_board[i][c])
        if len(row_numbers) != 9 or min(row_numbers) < 1 or max(row_numbers) > 9:
            return False # Ensure numbers are 1-9

        # Check column i
        col_numbers = set()
        for r in range(9):
            if solved_board[r][i] in col_numbers:
                return False
            col_numbers.add(solved_board[r][i])
        if len(col_numbers) != 9 or min(col_numbers) < 1 or max(col_numbers) > 9:
            return False # Ensure numbers are 1-9

    # Check 3x3 boxes
    for box_r_start in range(0, 9, 3):
        for box_c_start in range(0, 9, 3):
            box_numbers = set()
            for r in range(box_r_start, box_r_start + 3):
                for c in range(box_c_start, box_c_start + 3):
                    if solved_board[r][c] in box_numbers:
                        return False
                    box_numbers.add(solved_board[r][c])
            if len(box_numbers) != 9 or min(box_numbers) < 1 or max(box_numbers) > 9:
                return False # Ensure numbers are 1-9

    # 4. Check input preservation (solved_board matches original_board for non-zero cells)
    for r in range(9):
        for c in range(9):
            if original_board[r][c] != 0 and original_board[r][c] != solved_board[r][c]:
                return False

    return True

def run_tests():
    test_cases = [
        # The 'expected' field is no longer used for direct comparison, but can be kept for documentation or specific solution checks if needed.
        {
            "name": "Basic Sudoku Puzzle",
            "board": [
                [5,3,0,0,7,0,0,0,0],
                [6,0,0,1,9,5,0,0,0],
                [0,9,8,0,0,0,0,6,0],
                [8,0,0,0,6,0,0,0,3],
                [4,0,0,8,0,3,0,0,1],
                [7,0,0,0,2,0,0,0,6],
                [0,6,0,0,0,0,2,8,0],
                [0,0,0,4,1,9,0,0,5],
                [0,0,0,0,8,0,0,7,9]
            ],
            "expected": [ # Keeping expected for clarity, though not directly used for comparison anymore
                [5,3,4,6,7,8,9,1,2],
                [6,7,2,1,9,5,3,4,8],
                [1,9,8,3,4,2,5,6,7],
                [8,5,9,7,6,1,4,2,3],
                [4,2,6,8,5,3,7,9,1],
                [7,1,3,9,2,4,8,5,6],
                [9,6,1,5,3,7,2,8,4],
                [2,8,7,4,1,9,6,3,5],
                [3,4,5,2,8,6,1,7,9]
            ]
        },
        {
            "name": "Empty Board",
            "board": [
                [0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0,0]
            ],
            "expected": [ # Keeping expected for clarity, though not directly used for comparison anymore
                [1,2,3,4,5,6,7,8,9],
                [4,5,6,7,8,9,1,2,3],
                [7,8,9,1,2,3,4,5,6],
                [2,3,4,5,6,7,8,9,1],
                [5,6,7,8,9,1,2,3,4],
                [8,9,1,2,3,4,5,6,7],
                [3,4,5,6,7,8,9,1,2],
                [6,7,8,9,1,2,3,4,5],
                [9,1,2,3,4,5,6,7,8]
            ]
        }
    ]

    all_passed = True
    for test in test_cases:
        # Create a deep copy of the board as the solver modifies it in-place
        board_copy = json.loads(json.dumps(test["board"])) 
        try:
            actual_json = solve_sudoku(board_copy)
            _llm_raw_output_ = actual_json

            actual_result = None

            if isinstance(_llm_raw_output_, (int, float, bool)): # Direct number/boolean

                actual_result = _llm_raw_output_

            elif isinstance(_llm_raw_output_, str):

                try:

                    actual_result = json.loads(_llm_raw_output_)

                except json.JSONDecodeError:

                    actual_result = _llm_raw_output_  # Treat as raw string if JSON parsing fails

            else:

                actual_result = _llm_raw_output_  # For other types (list, dict, None), assume direct comparison is intended

            
            # Use the new verification function
            if is_valid_sudoku_solution(test["board"], actual_result):
                pass
            else:
                all_passed = False
                print("FAILURE")
                print(f"__FAILED_TEST_INPUT__:board={test['board']}")
                print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}") # Still print expected for context
                print(f"__FAILED_TEST_ACTUAL__:{actual_json}")
                break
        except Exception as e:
            all_passed = False
            print("FAILURE")
            print(f"__FAILED_TEST_INPUT__:board={test['board']}")
            print(f"__FAILED_TEST_EXPECTED__:{json.dumps(test['expected'])}")
            print(f"__FAILED_TEST_ACTUAL__:Exception occurred: {e}")
            break

    if all_passed:
        print("SUCCESS")

if __name__ == "__main__":
    run_tests()
