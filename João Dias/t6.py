def encontrar_candidatos(matriz):
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    linhas_candidatas = []
    colunas_candidatas = []

    # Verificar cada linha
    for r in range(num_linhas):
        conta = 0
        for c in range(num_colunas):
            if matriz[r][c] == -1:
                conta = conta + 1
        if conta * 2 >= num_colunas:
            linhas_candidatas.append(r)

    # Verificar cada coluna
    for c in range(num_colunas):
        conta = 0
        for r in range(num_linhas):
            if matriz[r][c] == -1:
                conta = conta + 1
        if conta * 2 >= num_linhas:
            colunas_candidatas.append(c)

    return linhas_candidatas, colunas_candidatas


def tarefa_6_firebreaks(matriz):
    if matriz is None or len(matriz) == 0:
        print("Error: no file loaded yet.")
        return

    linhas_candidatas, colunas_candidatas = encontrar_candidatos(matriz)

    if len(linhas_candidatas) == 0 and len(colunas_candidatas) == 0:
        print("There are no natural firebreaks.")
    else:
        print("Natural firebreak candidates:")
        for r in linhas_candidatas:
            print("Row " + str(r))
        for c in colunas_candidatas:
            print("Column " + str(c))


