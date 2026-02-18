import json

def spiral_matrix_traversal(matrix):
    """
    Traverses a matrix in spiral order and returns the elements as a JSON-formatted string.

    Args:
        matrix: A 2D list representing the matrix.

    Returns:
        A JSON-formatted string containing the elements in spiral order.
    """
    if not matrix:
        return json.dumps([])

    if not matrix[0]:
        return json.dumps([])

    rows = len(matrix)
    cols = len(matrix[0])
    result = []
    top = 0
    bottom = rows - 1
    left = 0
    right = cols - 1

    while top <= bottom and left <= right:
        # Traverse Right
        for i in range(left, right + 1):
            result.append(matrix[top][i])
        top += 1

        # Traverse Down
        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1

        if top <= bottom:
            # Traverse Left
            for i in range(right, left - 1, -1):
                result.append(matrix[bottom][i])
            bottom -= 1

        if left <= right:
            # Traverse Up
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1

    return json.dumps(result)