def nivel(valor):
    if valor == -1:
        return "."
    elif valor < 20:
        return "L"
    elif valor < 40:
        return "M"
    elif valor < 60:
        return "H"
    elif valor < 80:
        return "V"
    else:
        return "X"


def direcao_vento(vento):
    # devolve (variação da linha, variação da coluna) PARA ONDE o vento sopra
    if vento == "N":
        return 1, 0
    elif vento == "S":
        return -1, 0
    elif vento == "E":
        return 0, -1
    elif vento == "W":
        return 0, 1


def cel_a_arder(num_linhas, num_colunas):
    a_arder = []
    for l in range(num_linhas):
        linha = []
        for c in range(num_colunas):
            linha.append(False)
        a_arder.append(linha)
    return a_arder


def propagar_fogo(matriz, a_arder, vento):
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])
    vento_l, vento_c = direcao_vento(vento)

    novo = []
    for l in range(num_linhas):
        novo.append(a_arder[l].copy())

    var_linha = [-1, 0, 1, 0]   # Norte(-1,0), Este(0,1), Sul(1,0), Oeste(0,-1)
    var_colunas = [0, 1, 0, -1]

    for l in range(num_linhas):
        for c in range(num_colunas):
            if a_arder[l][c]:  # só as células que estão a arder
                for k in range(4):
                    vl = l + var_linha[k]
                    vc = c + var_colunas[k]

                    if 0 <= vl < num_linhas and 0 <= vc < num_colunas:  # o vizinho está dentro da matriz?
                        n = nivel(matriz[vl][vc])
                        if n == "H" or n == "V" or n == "X":
                            novo[vl][vc] = True
                        elif n == "M" and var_linha[k] == vento_l and var_colunas[k] == vento_c:
                            novo[vl][vc] = True
    return novo


def mostrar_mapa(matriz, a_arder):
    for l in range(len(matriz)):
        texto = ""
        for c in range(len(matriz[0])):
            if a_arder[l][c]:
                simbolo = "*"
            else:
                simbolo = nivel(matriz[l][c])
            texto = texto + simbolo + " "
        print(texto.strip())


def tarefa_propagacao(dados):
    # Tarefa 8: pede a ignição e o vento, faz 1 passo e mostra o mapa
    matriz = dados[0]

    try:
        linha = int(input("Ignition row: "))
        coluna = int(input("Ignition column: "))
    except ValueError:
        print("Error: the ignition position must be two integers.")
        return

    if linha < 0 or linha >= len(matriz) or coluna < 0 or coluna >= len(matriz[0]):
        print("Error: the ignition cell is outside the matrix.")
        return
    if matriz[linha][coluna] == -1:
        print("Error: the ignition cell must be combustible.")
        return

    vento = input("Wind from (N, S, E, W): ").strip().upper()
    if vento not in ["N", "S", "E", "W"]:
        print("Error: the wind direction must be N, S, E or W.")
        return

    a_arder = cel_a_arder(len(matriz), len(matriz[0]))
    a_arder[linha][coluna] = True
    a_arder = propagar_fogo(matriz, a_arder, vento)

    print("State after 1 step (ignition (" + str(linha) + ", " + str(coluna)
          + "), wind from " + vento + "):")
    mostrar_mapa(matriz, a_arder)


#from t1 import carregar_ficheiro
#dados, erro = carregar_ficheiro("valbom.txt")
#tarefa_propagacao(dados)
