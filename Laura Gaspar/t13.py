from t3 import nivel_risco
from t5 import calcular_estatisticas, NIVEIS, NOMES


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

    contadores, total, soma, maximo, posicao = calcular_estatisticas(matriz)

    if total > 0:
        for k in range(len(NIVEIS)):
            percentagem = contadores[k] * 100 / total

            ficheiro.write(f"{NIVEIS[k]} ({NOMES[k]}): "
                           f"{percentagem:.2f}%\n")

        media = soma / total

        ficheiro.write(f"Average of combustible cells: {media:.2f}\n")
        ficheiro.write(f"Maximum value: {maximo} at {posicao}\n")

    else:
        ficheiro.write("No combustible cells.\n")

    ficheiro.close()

    print("Report written to '" + nome + "'.")