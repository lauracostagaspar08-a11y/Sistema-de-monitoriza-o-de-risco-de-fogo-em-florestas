def celula_segura(valor):
    # Segura apenas se for L (0 a 19) ou M (20 a 39)
    return 0 <= valor <= 39


def e_borda(r, c, num_linhas, num_colunas):
    return r == 0 or r == num_linhas - 1 or c == 0 or c == num_colunas - 1


def tarefa_11_rota_evacuacao(matriz):
    if matriz is None or len(matriz) == 0:
        print("Error: no file loaded yet.")
        return

    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    r_inicio = int(input("Village row: "))
    c_inicio = int(input("Village column: "))

    # Validar se está dentro do mapa e se a própria aldeia é L ou M
    if r_inicio < 0 or r_inicio >= num_linhas or c_inicio < 0 or c_inicio >= num_colunas:
        print("No safe route")
        return

    if not celula_segura(matriz[r_inicio][c_inicio]):
        print("No safe route")
        return

    # Caso especial: a aldeia já está na borda (0 passos)
    if e_borda(r_inicio, c_inicio, num_linhas, num_colunas):
        print("Route: (" + str(r_inicio) + ", " + str(c_inicio) + ")")
        print("Steps: 0")
        return

    # Fila de espera para explorar por camadas (1 passo, 2 passos, 3 passos...)
    fila = [(r_inicio, c_inicio, [(r_inicio, c_inicio)])]
    visitados = [(r_inicio, c_inicio)]

    # Direções: Norte (-1, 0), Este (0, 1), Sul (1, 0), Oeste (0, -1)
    direcoes = [(-1, 0), (0, 1), (1, 0), (0, -1)]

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

        for dr, dc in direcoes:
            nr = r + dr
            nc = c + dc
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


# --- Bloco apenas para testares sozinho (o main.py ignora esta parte) ---
if __name__ == "__main__":
    ficheiro = open("Valbom.txt", "r")
    linhas = ficheiro.readlines()
    ficheiro.close()

    matriz_teste = []
    for l in linhas[2:]:
        if l.strip() != "":
            partes = l.split()
            linha_numeros = []
            for p in partes:
                linha_numeros.append(int(p))
            matriz_teste.append(linha_numeros)

    tarefa_11_rota_evacuacao(matriz_teste)