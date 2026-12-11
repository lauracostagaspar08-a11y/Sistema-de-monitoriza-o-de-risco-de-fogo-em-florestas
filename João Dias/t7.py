def media_janela(matriz, r, c, raio):
    soma = 0
    conta_combustiveis = 0

    for i in range(r - raio, r + raio + 1):
        for j in range(c - raio, c + raio + 1):
            valor = matriz[i][j]
            if valor != -1:
                soma = soma + valor
                conta_combustiveis = conta_combustiveis + 1

    if conta_combustiveis == 0:
        return None

    return round(soma / conta_combustiveis, 2)


def tarefa_7_torre_vigia(matriz):
    if matriz is None or len(matriz) == 0:
        print("Error: no file loaded yet.")
        return

    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    # O maior K permitido é o menor lado da matriz
    max_k = num_linhas
    if num_colunas < num_linhas:
        max_k = num_colunas

    k = int(input("Enter K: "))

    # Validar K: tem de ser ímpar, >= 1 e <= max_k
    if k < 1 or k > max_k or k % 2 == 0:
        print("Invalid K: it must be odd, at least 1 and at most " + str(max_k) + ".")
        return

    raio = k // 2
    melhor_media = -1.0
    melhor_r = -1
    melhor_c = -1

    # Percorrer todos os centros possíveis (r, c) onde cabe uma janela K x K
    for r in range(raio, num_linhas - raio):
        for c in range(raio, num_colunas - raio):
            media = media_janela(matriz, r, c, raio)
            if media is not None and media > melhor_media:
                melhor_media = media
                melhor_r = r
                melhor_c = c

    if melhor_r == -1:
        print("No suitable location.")
    else:
        print("Watchtower at (" + str(melhor_r) + ", " + str(melhor_c) + ")")
        print("Average of the window: " + f"{melhor_media:.2f}")
