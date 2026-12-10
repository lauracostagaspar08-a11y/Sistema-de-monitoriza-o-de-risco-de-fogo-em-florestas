from t9 import pedir_ignicao_e_vento, simular_ate_parar


def criar_corta_fogo(matriz, tipo, indice):
    nova_matriz = []

    for linha in matriz:
        nova_matriz.append(linha.copy())

    if tipo == "R":
        for c in range(len(matriz[0])):
            nova_matriz[indice][c] = -1

    else:
        for l in range(len(matriz)):
            nova_matriz[l][indice] = -1

    return nova_matriz


def tarefa_16_corta_fogo(dados):
    if dados is None:
        print("Error: no file loaded yet.")
        return

    matriz = dados[0]

    tipo = input("Firebreak type (R/C): ").strip().upper()

    if tipo not in ["R", "C"]:
        print("Error: invalid firebreak type.")
        return

    try:
        indice = int(input("Firebreak index: "))
    except ValueError:
        print("Error: invalid index.")
        return

    if tipo == "R":
        limite = len(matriz)
    else:
        limite = len(matriz[0])

    if indice < 0 or indice >= limite:
        print("Error: firebreak outside the matrix.")
        return

    pedido = pedir_ignicao_e_vento(matriz)

    if pedido is None:
        return

    linha, coluna, vento = pedido

    try:
        aldeia_l = int(input("Village row: "))
        aldeia_c = int(input("Village column: "))
    except ValueError:
        print("Error: invalid village position.")
        return

    if not (0 <= aldeia_l < len(matriz) and
            0 <= aldeia_c < len(matriz[0])):
        print("Error: village outside the matrix.")
        return

    if tipo == "R":
        if indice == linha or indice == aldeia_l:
            print("Error: firebreak covers ignition or village.")
            return

    else:
        if indice == coluna or indice == aldeia_c:
            print("Error: firebreak covers ignition or village.")
            return

    nova_matriz = criar_corta_fogo(matriz, tipo, indice)

    sem_corta_fogo, passos1 = simular_ate_parar(
        matriz, linha, coluna, vento)

    com_corta_fogo, passos2 = simular_ate_parar(
        nova_matriz, linha, coluna, vento)

    arde_sem = sem_corta_fogo[aldeia_l][aldeia_c]
    arde_com = com_corta_fogo[aldeia_l][aldeia_c]

    if matriz[aldeia_l][aldeia_c] < 20:
        arde_sem = False
        arde_com = False

    if arde_sem:
        print("Without firebreak: the village burns.")
    else:
        print("Without firebreak: the village does not burn.")

    if arde_com:
        print("With firebreak: the village burns.")
    else:
        print("With firebreak: the village does not burn.")

    if not arde_sem:
        print("The village was not at risk.")
    elif not arde_com:
        print("The firebreak protects the village.")
    else:
        print("The firebreak does not protect the village.")