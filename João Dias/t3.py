from t1 import carregar_ficheiro


def nivel_risco(valor):
    if valor == -1:
        return "."
    elif valor <= 19:
        return "L"
    elif valor <= 39:
        return "M"
    elif valor <= 59:
        return "H"
    elif valor <= 79:
        return "V"
    else:
        return "X"


def tarefa_3_mapa_risco(matriz):
    if matriz is None or len(matriz) == 0:
        print("Error: no file loaded yet.")
        return None

    mapa = []
    for linha in matriz:
        nova_linha = []
        for valor in linha:
            nova_linha.append(nivel_risco(valor))
        mapa.append(nova_linha)

    for linha in mapa:
        print(" ".join(linha))

    return mapa
