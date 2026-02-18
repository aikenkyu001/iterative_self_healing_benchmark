import json

def compress_sparse_matrix(matrix):
    if not matrix or not matrix[0]:
        return json.dumps({"compressed_form": [], "decompressed_form": []})
    rows = len(matrix)
    max_cols = 0
    for r in range(rows):
        current_row = matrix[r]
        if current_row and len(current_row) > max_cols:
            max_cols = len(current_row)
    compressed_form = []
    decompressed_form = []

    for r in range(rows):
        new_row = []
        for c in range(max_cols):
            new_row.append(0)
        decompressed_form.append(new_row)

    for r in range(rows):
        current_row = matrix[r]
        current_row_cols = len(current_row)
        for c in range(current_row_cols):
            if matrix[r][c] != 0:
                compressed_form.append([r, c, matrix[r][c]])

    for tuple_ in compressed_form:
        r = tuple_[0]
        c = tuple_[1]
        val = tuple_[2]
        decompressed_form[r][c] = val

    result_dict = {"compressed_form": compressed_form, "decompressed_form": decompressed_form}
    return json.dumps(result_dict)