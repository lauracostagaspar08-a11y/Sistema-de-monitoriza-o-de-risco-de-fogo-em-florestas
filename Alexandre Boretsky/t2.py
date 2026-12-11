def matrix_display(matrix):
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] == -1:
              matrix[i][j] = "--"

        print(str(matrix[i][j]).rjust(largura), end="")

    largura = 2
    for i in range(len(matrix)):
     for j in range(len(matrix[i])):
        if matrix[i][j] != -1:
            if len(str(matrix[i][j])) > largura:
                largura = len(str(matrix[i][j]))