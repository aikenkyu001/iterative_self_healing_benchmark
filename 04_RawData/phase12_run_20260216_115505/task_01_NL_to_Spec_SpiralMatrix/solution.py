import copy

def is_safe(matrix, row, col):
    return 0 <= row < len(matrix) and 0 <= col < len(matrix[0])

def find_empty_cell(matrix):
    for row in range(len(matrix)):
        for col in range(len(matrix[0])):
            if matrix[row][col] == 0:
                return row, col
    return None

def sublist(matrix, start, end):
    return [row[start:end] for row in matrix]

def first_row(matrix):
    return matrix[0]

def last_row(matrix):
    return matrix[-1]

def first_col(matrix):
    return [row[0] for row in matrix]

def last_col(matrix):
    return [row[-1] for row in matrix]

def sub_matrix(matrix):
    row, col = find_empty_cell(matrix)
    matrix[row][col] = 0
    return [row[:col] + row[col+1:], matrix[1:]]

def reverse(matrix):
    return matrix[::-1]

def concat(*args):
    return [item for sublist in args for item in sublist]

def spiral_matrix_traversal(matrix):
    if not matrix:
        return []
    if len(matrix) == 1:
        return first_row(matrix)
    if len(matrix[0]) == 1:
        return first_col(matrix)

    top_row = sublist(first_row(matrix), 0, -1)
    right_col = sublist(last_col(matrix), 0, -1)
    bottom_row = reverse(sublist(last_row(matrix), 1, None))
    left_col = reverse(sublist(first_col(matrix), 1, None))
    outer_layer = concat(top_row, right_col, bottom_row, left_col)

    inner_matrix = copy.deepcopy(matrix)
    inner_matrix.pop(0)
    inner_matrix.pop()
    for row in inner_matrix:
        row.pop(0)
        row.pop()
    return concat(outer_layer, spiral_matrix_traversal(inner_matrix))