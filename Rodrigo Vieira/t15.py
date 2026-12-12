def maior_valor(matriz):
    # maior valor da matriz
    maior = -1
    for linha in matriz:
        for valor in linha:
            if valor > maior:
                maior = valor
    return maior


def explorar(matriz, limite):
    # parte da coluna 0 e guarda em "anterior" de onde veio cada célula
    # (None = não alcançada, (-1, -1) = célula de partida)
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    anterior = []
    for l in range(num_linhas):
        anterior.append([None] * num_colunas)

    fila = []
    for l in range(num_linhas):
        if matriz[l][0] != -1 and matriz[l][0] <= limite:
            anterior[l][0] = (-1, -1)
            fila.append((l, 0))

    var_linha = [-1, 0, 1, 0]   # Norte, Este, Sul, Oeste
    var_coluna = [0, 1, 0, -1]

    while len(fila) > 0:
        l, c = fila.pop(0)
        for k in range(4):
            vl = l + var_linha[k]
            vc = c + var_coluna[k]
            if vl >= 0 and vl < num_linhas and vc >= 0 and vc < num_colunas:
                valor = matriz[vl][vc]
                if anterior[vl][vc] == None and valor != -1 and valor <= limite:
                    anterior[vl][vc] = (l, c)
                    fila.append((vl, vc))

    return anterior


def chegada_este(anterior):
    # linha da primeira célula alcançada na última coluna, ou -1
    ultima = len(anterior[0]) - 1
    for l in range(len(anterior)):
        if anterior[l][ultima] != None:
            return l
    return -1


def construir_rota(anterior, linha, coluna):
    # anda para trás até à partida, pondo cada célula no início da lista
    rota = []
    while linha != -1:
        rota = [(linha, coluna)] + rota
        linha, coluna = anterior[linha][coluna]
    return rota


def travessia_segura(matriz):
    # testa limites 0, 1, 2, ...; o primeiro que funciona é o perigo mínimo
    ultima = len(matriz[0]) - 1
    for limite in range(0, maior_valor(matriz) + 1):
        anterior = explorar(matriz, limite)
        linha_fim = chegada_este(anterior)
        if linha_fim != -1:
            rota = construir_rota(anterior, linha_fim, ultima)
            return limite, rota
    return None


def tarefa_travessia(dados):
    # Tarefa 15: mostra o perigo mínimo e uma rota que o consegue
    if dados == None:
        print("Error: no file loaded yet.")
        return

    matriz = dados[0]
    resultado = travessia_segura(matriz)

    if resultado == None:
        print("No crossing possible.")
        return

    perigo, rota = resultado
    texto = ""
    for i in range(len(rota)):
        if i > 0:
            texto = texto + " -> "
        texto = texto + "(" + str(rota[i][0]) + ", " + str(rota[i][1]) + ")"

    print("Minimum danger: " + str(perigo))
    print("Route: " + texto)


#from t1 import carregar_ficheiro
#dados, erro = carregar_ficheiro("valbom.txt")
#tarefa_travessia(dados)
