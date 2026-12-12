def matrix_display(matriz):
    largura = 2
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] != -1:
                if len(str(matriz[i][j])) > largura:
                    largura = len(str(matriz[i][j]))

    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == -1:
                matriz[i][j] = "--"

            print(str(matriz[i][j]).rjust(largura), end="")
        print()