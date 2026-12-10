def tarefa_6_firebreak(matriz):
    if matriz is None or len(matriz) == 0:
        print("Error: no file loaded yet.")
        return

    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    linhas_candidatas = []
    colunas_candidatas = []

    # 1. Verificar cada linha (de cima para baixo)
    for r in range(num_linhas): 
        conta = 0
        for c in range(num_colunas):
            if matriz[r][c] == -1:
                conta = conta + 1
        if conta * 2 >= num_colunas:
            linhas_candidatas.append(r)

    # 2. Verificar cada coluna (da esquerda para a direita)
    for c in range(num_colunas):
        conta = 0
        for r in range(num_linhas):
            if matriz[r][c] == -1:
                conta = conta + 1
        if conta * 2 >= num_linhas:
            colunas_candidatas.append(c)

    # 3. Imprimir o resultado no formato exato do enunciado
    if len(linhas_candidatas) == 0 and len(colunas_candidatas) == 0:
        print("There are no natural firebreaks.")
    else:
        print("Natural firebreak candidates:")
        for r in linhas_candidatas:
            print("Row " + str(r))
        for c in colunas_candidatas:
            print("Column " + str(c))

