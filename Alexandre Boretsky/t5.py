from t3 import nivel_risco

NIVEIS = ["L", "M", "H", "V", "X"]
NOMES = ["Low", "Moderate", "High", "Very high", "Maximum"]


def calcular_estatisticas(matriz):
    contadores = [0, 0, 0, 0, 0]
    total = 0
    soma = 0
    maior = -1
    posicao = (-1, -1)

    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == -1:
                continue

            total += 1
            soma += matriz[i][j]

            nivel = nivel_risco(matriz[i][j])
            indice = NIVEIS.index(nivel)
            contadores[indice] += 1

            if matriz[i][j] > maior:
                maior = matriz[i][j]
                posicao = (i, j)

    return contadores, total, soma, maior, posicao



def estatisticas(matriz):
    contadores, total, soma, maior, posicao = calcular_estatisticas(matriz)

    if total == 0:
        print("Não existem celulas de combustivel.")
        return

    for k in range(len(NIVEIS)):
        percentagem = contadores[k] / total * 100
        print(f"{NIVEIS[k]} ({NOMES[k]}): {percentagem:.2f}%")

    print(f"Average of combustible cells: {soma / total:.2f}")
    print(f"Maximum value: {maior} at {posicao}")