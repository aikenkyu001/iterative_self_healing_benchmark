def spiral_matrix_traversal(matrix):
    result = []
    top = 0
    bottom = len(matrix) - 1
    left = 0
    right = len(matrix[0]) - 1
    
    while left <= right and top <= bottom:
        # Traverse Right
        for i in range(right, left - 1, -1):
            result.append(matrix[top][i])
        top += 1
        
        # Traverse Down
        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1
        
        if top <= bottom:
            # Traverse Left (Conditional)
            for i in range(left, right + 1):
                result.append(matrix[bottom][i])
            bottom -= 1
        
        if left <= right:
            # Traverse Up (Conditional)
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1
    
    return result