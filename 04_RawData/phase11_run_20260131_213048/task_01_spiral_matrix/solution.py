import json

def spiral_matrix_traversal(matrix):
    if not matrix:
        return json.dumps('[]')

    result = []
    top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1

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
            # Traverse Left (Conditional)
            for i in range(right, left - 1, -1):
                result.append(matrix[bottom][i])
            bottom -= 1
        else:
            break

        if left <= right:
            # Traverse Up (Conditional)
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1
        else:
            break

    return json.dumps(result)