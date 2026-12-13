import os
from datetime import datetime
from t3 import nivel_risco

def ler_medicao(caminho):

    with open(caminho, "r") as ficheiro:
        linhas = ficheiro.readlines()

    cabecalho = linhas[0].strip().split(";")

    regiao = cabecalho[0]
    data = cabecalho[1]
    hora = cabecalho[2]

    data_hora = datetime.strptime(
        data + " " + hora,
        "%d/%m/%Y %H:%M"
    )

    dimensoes = linhas[1].replace(";", " ").split()
    numero_linhas = int(dimensoes[0])
    numero_colunas = int(dimensoes[1])

    matriz = []

    for linha in linhas[2:]:
        valores = linha.split()

        linha_matriz = []

        for valor in valores:
            valor = int(valor)

            if valor < -1:
                raise ValueError("Invalido")

            linha_matriz.append(valor)

        matriz.append(linha_matriz)

    
    if len(matriz) != numero_linhas:
        raise ValueError("Numero invalido de linhas")

    for linha in matriz:
        if len(linha) != numero_colunas:
            raise ValueError("Numero invalido de colunas")

    return regiao, data_hora, matriz


def carregar_medicoes(pasta):

    medicoes = []

    for nome in os.listdir(pasta):

        if nome.endswith(".txt"):

            caminho = os.path.join(pasta, nome)

            regiao, data_hora, matriz = ler_medicao(caminho)

            medicoes.append((data_hora, matriz))

    medicoes.sort()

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

    medicoes = carregar_medicoes(pasta)

    if len(medicoes) < 2:
        print("Not enough measurements.")
        return

    
    primeira_matriz = medicoes[0][1]

    for data_hora, matriz in medicoes:

        if len(matriz) != len(primeira_matriz):
            print("Inconsistent matrix dimensions.")
            return

        for i in range(len(matriz)):
            if len(matriz[i]) != len(primeira_matriz[i]):
                print("Inconsistent matrix dimensions.")
                return

    
    for i in range(len(medicoes) - 1):

        data1 = medicoes[i][0]
        data2 = medicoes[i + 1][0]

        matriz1 = medicoes[i][1]
        matriz2 = medicoes[i + 1][1]

        percentagem = calcular_mudancas(matriz1, matriz2)

        print(f"Changes from {data1} to {data2}: {percentagem:.2f}%")

    
    primeira = medicoes[0][1]
    ultima = medicoes[-1][1]

    maiores = tres_maiores_aumentos(primeira, ultima)

    print("Three largest increases:")

    for aumento, i, j in maiores:
        print(f"Position ({i}, {j}): +{aumento}")


evolucao_multidia("medicoes")