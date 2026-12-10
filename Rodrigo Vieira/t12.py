# Tarefa 12 (extra): Fuel Clusters (grupos de combustível)
# Autor: Rodrigo Vieira

from t3 import nivel_risco   # tarefa 3 (João): devolve a letra do nível de um valor

def ordem_nivel(letra):
    # transforma a letra num número para se poder comparar: L < M < H < V < X
    # devolve -1 se a letra não for um nível válido
    if letra == "L":
        return 0
    elif letra == "M":
        return 1
    elif letra == "H":
        return 2
    elif letra == "V":
        return 3
    elif letra == "X":
        return 4
    else:
        return -1


def pertence(valor, limiar):
    # True se a célula conta para os clusters (nível >= limiar)
    if valor == -1:  # células não combustíveis nunca contam
        return False
    return ordem_nivel(nivel_risco(valor)) >= ordem_nivel(limiar)


def tamanho_cluster(matriz, visitado, linha, coluna, limiar):
    # Marca como visitadas todas as células do cluster que começa em
    # (linha, coluna) e devolve quantas células tem.
    # Usa uma lista como "pilha" de células que ainda falta ver.
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    var_linha = [-1, 0, 1, 0]   # Norte, Este, Sul, Oeste
    var_coluna = [0, 1, 0, -1]

    visitado[linha][coluna] = True
    pendentes = [(linha, coluna)]
    tamanho = 0

    while len(pendentes) > 0:
        l, c = pendentes.pop()
        tamanho = tamanho + 1
        for k in range(4):
            vl = l + var_linha[k]
            vc = c + var_coluna[k]
            if vl >= 0 and vl < num_linhas and vc >= 0 and vc < num_colunas:
                if not visitado[vl][vc] and pertence(matriz[vl][vc], limiar):
                    visitado[vl][vc] = True
                    pendentes.append((vl, vc))

    return tamanho


def encontrar_clusters(matriz, limiar):
    # Devolve uma lista de tuplos (tamanho, linha, coluna), um por cluster.
    # Como a matriz é percorrida linha a linha, da esquerda para a direita,
    # a célula onde cada cluster começa é a sua primeira célula (row-major).
    visitado = []
    for l in range(len(matriz)):
        visitado.append([False] * len(matriz[0]))

    clusters = []
    for l in range(len(matriz)):
        for c in range(len(matriz[0])):
            if not visitado[l][c] and pertence(matriz[l][c], limiar):
                tamanho = tamanho_cluster(matriz, visitado, l, c, limiar)
                clusters.append((tamanho, l, c))
    return clusters


def ordenar_decrescente(lista):
    # Bubble sort (dado nas aulas), por ordem decrescente
    n = len(lista)
    trocou = True
    while trocou:
        trocou = False
        for i in range(n - 1):
            if lista[i] < lista[i + 1]:
                aux = lista[i]
                lista[i] = lista[i + 1]
                lista[i + 1] = aux
                trocou = True


def tarefa_clusters(dados):
    # Tarefa 12: pede o nível limiar e mostra os clusters
    if dados == None:
        print("Error: no file loaded yet.")
        return

    matriz = dados[0]

    limiar = input("Threshold level (L, M, H, V or X): ").strip().upper()
    if ordem_nivel(limiar) == -1:
        print("Error: the threshold must be L, M, H, V or X.")
        return

    clusters = encontrar_clusters(matriz, limiar)

    tamanhos = []
    for cluster in clusters:
        tamanhos.append(cluster[0])
    ordenar_decrescente(tamanhos)

    print("Number of clusters: " + str(len(clusters)))
    print("Sizes: " + str(tamanhos))

    if len(clusters) > 0:
        # o maior cluster; em caso de empate fica o primeiro (usa-se > e não >=)
        maior = clusters[0]
        for cluster in clusters:
            if cluster[0] > maior[0]:
                maior = cluster
        print("Largest cluster: " + str(maior[0]) + " cells, first cell ("
              + str(maior[1]) + ", " + str(maior[2]) + ")")


#from t1 import carregar_ficheiro
#dados, erro = carregar_ficheiro("valbom.txt")
#tarefa_clusters(dados)
