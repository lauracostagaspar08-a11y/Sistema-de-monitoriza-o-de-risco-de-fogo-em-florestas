from t3 import nivel_risco


def celula_segura(valor):
    # Segura apenas se for L ou M (usando a funcao da Tarefa 3)
    risco = nivel_risco(valor)
    return risco == "L" or risco == "M"


def e_borda(r, c, num_linhas, num_colunas):
    return r == 0 or r == num_linhas - 1 or c == 0 or c == num_colunas - 1


def tarefa_11_rota_evacuacao(matriz):
    if matriz is None or len(matriz) == 0:
        print("Error: no file loaded yet.")
        return

    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    try:
        r_inicio = int(input("Village row: "))
        c_inicio = int(input("Village column: "))
    except ValueError:
        print("Error: the village position must be two integers.")
        return

    # Validar se esta dentro do mapa e se a propria aldeia e L ou M
    if r_inicio < 0 or r_inicio >= num_linhas or c_inicio < 0 or c_inicio >= num_colunas:
        print("No safe route")
        return

    if not celula_segura(matriz[r_inicio][c_inicio]):
        print("No safe route")
        return

    # Caso especial: a aldeia ja esta na borda (0 passos)
    if e_borda(r_inicio, c_inicio, num_linhas, num_colunas):
        print("Route: (" + str(r_inicio) + ", " + str(c_inicio) + ")")
        print("Steps: 0")
        return

    # Fila para explorar por camadas (1 passo, 2 passos, 3 passos...)
    fila = [(r_inicio, c_inicio, [(r_inicio, c_inicio)])]
    visitados = [(r_inicio, c_inicio)]

    # Direcoes: Norte (-1, 0), Este (0, 1), Sul (1, 0), Oeste (0, -1)
    var_linha = [-1, 0, 1, 0]
    var_colunas = [0, 1, 0, -1]

    melhor_rota = None
    menor_distancia = -1

    indice = 0
    while indice < len(fila):
        r, c, caminho = fila[indice]
        indice = indice + 1

        if menor_distancia != -1 and len(caminho) - 1 > menor_distancia:
            break

        if e_borda(r, c, num_linhas, num_colunas):
            dist = len(caminho) - 1
            if menor_distancia == -1:
                menor_distancia = dist
                melhor_rota = caminho
            else:
                borda_atual = (r, c)
                melhor_borda = melhor_rota[-1]
                if borda_atual < melhor_borda:
                    melhor_rota = caminho
            continue

        for k in range(4):
            nr = r + var_linha[k]
            nc = c + var_colunas[k]
            if 0 <= nr < num_linhas and 0 <= nc < num_colunas:
                if (nr, nc) not in visitados and celula_segura(matriz[nr][nc]):
                    visitados.append((nr, nc))
                    novo_caminho = caminho + [(nr, nc)]
                    fila.append((nr, nc, novo_caminho))

    if melhor_rota is None:
        print("No safe route")
    else:
        partes_texto = []
        for pos in melhor_rota:
            partes_texto.append("(" + str(pos[0]) + ", " + str(pos[1]) + ")")
        print("Route: " + " -> ".join(partes_texto))
        print("Steps: " + str(menor_distancia))