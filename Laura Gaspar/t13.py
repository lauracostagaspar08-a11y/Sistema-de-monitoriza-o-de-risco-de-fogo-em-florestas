from t3 import nivel_risco
from t9 import contar_combustiveis


def simbolo_risco(valor):
    nivel = nivel_risco(valor)

    if nivel == ".":
        return "~"
    elif nivel == "L":
        return "."
    elif nivel == "M":
        return ":"
    elif nivel == "H":
        return "+"
    elif nivel == "V":
        return "*"
    else:
        return "#"


def tarefa_13_relatorio(dados):
    if dados is None:
        print("Error: no file loaded yet.")
        return

    matriz, regiao, data, hora = dados

    nome = input("Report filename: ").strip()

    ficheiro = open(nome, "w", encoding="utf-8")

    ficheiro.write("Report - " + regiao + " - "
                   + data + " " + hora + "\n\n")

    ficheiro.write("Matrix:\n")

    for linha in matriz:
        for valor in linha:
            if valor == -1:
                ficheiro.write("-- ")
            else:
                ficheiro.write(str(valor) + " ")
        ficheiro.write("\n")

    ficheiro.write("\nSymbol map:\n")

    for linha in matriz:
        for valor in linha:
            ficheiro.write(simbolo_risco(valor) + " ")
        ficheiro.write("\n")

    ficheiro.write("\nStatistics:\n")

    total = contar_combustiveis(matriz)

    for nivel in ["L", "M", "H", "V", "X"]:
        conta = 0

        for linha in matriz:
            for valor in linha:
                if nivel_risco(valor) == nivel:
                    conta = conta + 1

        if total > 0:
            percentagem = conta * 100 / total
        else:
            percentagem = 0

        ficheiro.write(f"{nivel}: {percentagem:.2f}%\n")

    soma = 0
    maximo = -1

    for l in range(len(matriz)):
        for c in range(len(matriz[l])):
            valor = matriz[l][c]

            if valor != -1:
                soma = soma + valor

                if valor > maximo:
                    maximo = valor
                    linha_max = l
                    coluna_max = c

    if total > 0:
        media = soma / total
        ficheiro.write(f"Average: {media:.2f}\n")
        ficheiro.write(f"Maximum: {maximo} at "
                       f"({linha_max}, {coluna_max})\n")
    else:
        ficheiro.write("No combustible cells.\n")

    ficheiro.close()

    print("Report written to '" + nome + "'.")