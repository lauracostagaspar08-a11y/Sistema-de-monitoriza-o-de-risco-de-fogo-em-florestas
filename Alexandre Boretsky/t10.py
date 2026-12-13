import os
from datetime import datetime
from t3 import nivel_risco
from t1 import carregar_ficheiro


def ler_medicao(caminho):
    dados, erro = carregar_ficheiro(caminho)

    if erro:
        raise ValueError(erro)

    matriz, regiao, data, hora = dados

    data_hora = datetime.strptime(
        data + " " + hora,
        "%Y/%m/%d %H:%M"
    )

    if len(matriz) == 0 or len(matriz[0]) == 0:
        raise ValueError("Invalid matrix dimensions.")

    return regiao, data_hora, matriz


def carregar_medicoes(pasta):
    medicoes = []

    for nome in os.listdir(pasta):

        if nome.endswith(".txt"):

            caminho = os.path.join(pasta, nome)

            try:
                regiao, data_hora, matriz = ler_medicao(caminho)

            except (ValueError, OSError) as erro:
                raise ValueError(nome + ": " + str(erro))

            medicoes.append((data_hora, matriz, nome))

    medicoes.sort(key=lambda elemento: elemento[0])

    return medicoes


def calcular_mudancas(matriz1, matriz2):
    total = 0
    mudaram = 0

    for i in range(len(matriz1)):
        for j in range(len(matriz1[i])):

            valor1 = matriz1[i][j]
            valor2 = matriz2[i][j]

            if valor1 == -1 or valor2 == -1:
                continue

            total += 1

            nivel1 = nivel_risco(valor1)
            nivel2 = nivel_risco(valor2)

            if nivel1 != nivel2:
                mudaram += 1

    if total == 0:
        return 0

    percentagem = (mudaram / total) * 100

    return percentagem


def tres_maiores_aumentos(primeira, ultima):
    aumentos = []

    for i in range(len(primeira)):
        for j in range(len(primeira[i])):

            valor_inicial = primeira[i][j]
            valor_final = ultima[i][j]

            if valor_inicial == -1 or valor_final == -1:
                continue

            aumento = valor_final - valor_inicial

            aumentos.append((aumento, i, j))

    aumentos.sort(key=lambda elemento: elemento[0], reverse=True)

    return aumentos[:3]


def evolucao_multidia(pasta):

    if not os.path.isdir(pasta):
        print("Error: folder '" + pasta + "' not found.")
        return

    try:
        medicoes = carregar_medicoes(pasta)

    except (ValueError, OSError) as erro:
        print("Error:", erro)
        return

    if len(medicoes) < 2:
        print("Not enough measurements.")
        return

    primeira_matriz = medicoes[0][1]

    for data_hora, matriz, nome in medicoes:

        if len(matriz) != len(primeira_matriz):
            print("Inconsistent matrix dimensions:", nome)
            return

        for i in range(len(matriz)):
            if len(matriz[i]) != len(primeira_matriz[i]):
                print("Inconsistent matrix dimensions:", nome)
                return

    print("Measurements in chronological order:")

    for i in range(len(medicoes)):
        data_hora, matriz, nome = medicoes[i]

        data_texto = data_hora.strftime("%Y/%m/%d %H:%M")

        print(f"  {i + 1}. {data_texto} ({nome})")

    for i in range(len(medicoes) - 1):

        data1 = medicoes[i][0].strftime("%Y/%m/%d %H:%M")
        data2 = medicoes[i + 1][0].strftime("%Y/%m/%d %H:%M")

        matriz1 = medicoes[i][1]
        matriz2 = medicoes[i + 1][1]

        percentagem = calcular_mudancas(matriz1, matriz2)

        print(f"Change {data1} -> {data2}: "
              f"{percentagem:.2f}% of cells changed level")

    primeira = medicoes[0][1]
    ultima = medicoes[-1][1]

    maiores = tres_maiores_aumentos(primeira, ultima)

    print("Top 3 rises from the first to the last measurement:")

    for aumento, i, j in maiores:
        print(f"  ({i}, {j}): {aumento:+d}")
