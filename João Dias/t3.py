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


def carregar_ficheiro(nome):
    try:
        ficheiro = open(nome, "r")
    except FileNotFoundError:
        print("Error: file '" + nome + "' not found. Nothing was loaded.")
        return None

    linhas_lidas = ficheiro.readlines()
    ficheiro.close()

    linhas = []
    for l in linhas_lidas:
        if l.strip() != "":
            linhas.append(l)

    if len(linhas) < 2:
        print("Error: incomplete file. Nothing was loaded.")
        return None

    matriz = []
    for l in linhas[2:]:
        partes = l.split()
        linha_numeros = []
        for p in partes:
            linha_numeros.append(int(p))
        matriz.append(linha_numeros)

    mapa = []
    for linha in matriz:
        nova_linha = []
        for valor in linha:
            nova_linha.append(nivel_risco(valor))
        mapa.append(nova_linha)

    for linha in mapa:
        print(" ".join(linha))

    return mapa


#carregar_ficheiro("João Dias/valbom.txt")