def matrix_display(matrix):
    width = 2
    for row in matrix:
        for v in row:
            if v != -1 and len(str(v)) > width:
                width = len(str(v))
    for row in matrix:
        cells = []
        for v in row:
            text = "--" if v == -1 else str(v)
            cells.append(text.rjust(width))
        print(" ".join(cells))
        