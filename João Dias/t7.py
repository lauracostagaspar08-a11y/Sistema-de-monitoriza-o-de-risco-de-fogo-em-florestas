from t5 import calcular_estatisticas

def media_janela(matriz, r, c, raio):
    submatriz = []
    for i in range(r - raio, r + raio + 1):
        linha_janela = []
        for j in range(c - raio, c + raio + 1):
            linha_janela.append(matriz[i][j])
        submatriz.append(linha_janela)

    _, total, soma, _, _ = calcular_estatisticas(submatriz)
    if total == 0:
        return -1
    return soma / total


def tarefa_7_torre_vigia(matriz):
    if matriz is None or len(matriz) == 0:
        print("Error: no file loaded yet.")
        return

    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    try:
        k = int(input("Window size K (odd integer >= 3): "))
    except ValueError:
        print("Error: K must be an odd integer >= 3.")
        return

    if k < 3 or k % 2 == 0 or k > num_linhas or k > num_colunas:
        print("Error: invalid window size K.")
        return

    raio = k // 2
    melhor_media = -1
    melhor_pos = None

    for r in range(raio, num_linhas - raio):
        for c in range(raio, num_colunas - raio):
            if matriz[r][c] == -1:
                continue

            media = media_janela(matriz, r, c, raio)
            if media != -1 and media > melhor_media:
                melhor_media = media
                melhor_pos = (r, c)

    if melhor_pos is None:
        print("No valid watchtower location found.")
    else:
        print(f"Best watchtower location: {melhor_pos} with average risk {melhor_media:.2f}")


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

    tarefa_7_torre_vigia(matriz_teste)