
def e_inteiro(texto):
    # devolve True se o texto for um número inteiro, senão False
    try:
        int(texto)
        return True
    except ValueError:
        return False


def carregar_ficheiro(nome):
    try:
        ficheiro = open(nome, "r", encoding="utf-8")
    except FileNotFoundError:
        return None, "Error: file '" + nome + "' not found. Nothing was loaded."

    todas = ficheiro.readlines()
    ficheiro.close()

    linhas = []
    for l in todas:
        if l.strip() != "":
            linhas.append(l)

    if len(linhas) < 2:
        return None, "Error: incomplete file. Nothing was loaded."

    cabecalho = linhas[0].strip().split(";")
    if len(cabecalho) != 3:
        return None, "Error: invalid header. Nothing was loaded."

    regiao = cabecalho[0].strip()
    data = cabecalho[1].strip()
    hora = cabecalho[2].strip()

    dimensoes = linhas[1].split()
    if len(dimensoes) != 2 or not e_inteiro(dimensoes[0]) or not e_inteiro(dimensoes[1]):
        return None, "Error: invalid dimensions line. Nothing was loaded."

    num_linhas = int(dimensoes[0])
    num_colunas = int(dimensoes[1])

    if len(linhas) - 2 != num_linhas:
        return None, (
            "Error: the file has "
            + str(len(linhas) - 2)
            + " rows instead of "
            + str(num_linhas)
            + ". Nothing was loaded."
        )

    matriz = []
    for i in range(2, len(linhas)):
        valores = linhas[i].split()
        n_linha = i - 1

        if len(valores) != num_colunas:
            return None, (
                "Error: row "
                + str(n_linha)
                + " has "
                + str(len(valores))
                + " values instead of "
                + str(num_colunas)
                + ". Nothing was loaded."
            )

        linha_matriz = []
        for v in valores:
            if not e_inteiro(v):
                return None, (
                    "Error: invalid value "
                    + v
                    + " in row "
                    + str(n_linha)
                    + " (it must be an integer)."
                )
            numero = int(v)
            if numero < -1:
                return None, (
                    "Error: invalid value "
                    + str(numero)
                    + " in row "
                    + str(n_linha)
                    + " (the only negative value allowed is -1)."
                )
            linha_matriz.append(numero)
        matriz.append(linha_matriz)

    return (matriz, regiao, data, hora), None