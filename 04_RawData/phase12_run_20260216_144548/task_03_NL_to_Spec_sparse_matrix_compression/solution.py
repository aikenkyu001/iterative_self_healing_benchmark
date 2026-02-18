import json

def compress_sparse_matrix(matrix):
    compressed_form = []
    decompressed_form = [[0.0 for _ in range(max(len(row) for row in matrix))] for _ in range(len(matrix))]

    for i, row in enumerate(matrix):
        for j, val in enumerate(row):
            if val != 0.0:
                compressed_form.append([i, j, val])
            decompressed_form[i][j] = val

    return json.dumps({"compressed_form": compressed_form, "decompressed_form": decompressed_form})