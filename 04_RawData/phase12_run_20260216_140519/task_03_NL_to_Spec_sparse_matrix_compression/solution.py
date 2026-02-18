def compress_sparse_matrix(matrix):
    max_idx = {i: max((j for j, val in enumerate(row) if val != 0)) for i, row in enumerate(matrix)}
    compressed_matrix = [[val for j, val in enumerate(row) if j <= max_idx[i]] + [0] * (max(max_idx.values()) - len(row) + 1) for i, row in enumerate(matrix)]
    return {"compressed_form": compressed_matrix, "decompressed_form": matrix}