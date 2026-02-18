def compress_sparse_matrix(matrix):
    if not matrix:
        return {"compressed_form": [], "decompressed_form": []}

    rows = len(matrix)
    cols = len(matrix[0])

    def is_valid(board, row, col):
        return 0 <= row < rows and 0 <= col < cols and board[row][col] == 0

    def dfs(board, row, col):
        if board[row][col] == -1:
            return False
        board[row][col] = -1
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr, nc = row + dr, col + dc
            if is_valid(board, nr, nc):
                if not dfs(board, nr, nc):
                    return False
        return True

    def solve_util(board):
        compressed_form = []
        max_row_length = max(len(row) for row in matrix)
        decompressed_form = [[0]*cols for _ in range(rows)]

        for row in range(rows):
            for col in range(cols):
                if matrix[row][col] != 0:
                    compressed_form.append([row, col, matrix[row][col]])
                    decompressed_form[row][col] = matrix[row][col]

        decompressed_form = [[x for x in row if x != 0] for row in decompressed_form]

        return {"compressed_form": compressed_form, "decompressed_form": decompressed_form}

    result = solve_util(matrix)
    decompressed_form = result['decompressed_form']
    compressed_form = result['compressed_form']

    # Reconstruct the decompressed form from the compressed form
    decompressed_form_reconstructed = [[0]*cols for _ in range(rows)]
    for row, col, val in compressed_form:
        decompressed_form_reconstructed[row][col] = val

    return {"compressed_form": compressed_form, "decompressed_form": decompressed_form_reconstructed}