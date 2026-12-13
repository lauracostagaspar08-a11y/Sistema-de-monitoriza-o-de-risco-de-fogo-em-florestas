
from t3 import nivel_risco, tarefa_3_mapa_risco
from t2 import matrix_display


def vizinhos_risco(matriz, l, c):
    vizinhos = []

    for dl in [-1, 0, 1]:
        for dc in [-1, 0, 1]:

            if dl == 0 and dc == 0:
                continue

            vl = l + dl
            vc = c + dc

            if 0 <= vl < len(matriz) and 0 <= vc < len(matriz[0]):

                nivel = nivel_risco(matriz[vl][vc])

                if nivel in ["H", "V", "X"]:
                    vizinhos.append((vl, vc))

    return vizinhos


def melhor_posicao(matriz):
    maior = 0
    posicao = None
    melhores_vizinhos = []

    for l in range(len(matriz)):
        for c in range(len(matriz[l])):

            if matriz[l][c] != -1:

                vizinhos = vizinhos_risco(matriz, l, c)

                if len(vizinhos) > maior:
                    maior = len(vizinhos)
                    posicao = (l, c)
                    melhores_vizinhos = vizinhos

    return posicao, melhores_vizinhos


def tarefa_equipas(dados):
    if dados is None:
        print("Error: no file loaded yet.")
        return

    matriz = dados[0]

    try:
        n = int(input("Number of teams: "))
    except ValueError:
        print("Error: enter an integer.")
        return

    if n <= 0:
        print("Error: invalid number of teams.")
        return

    nova = []

    for linha in matriz:
        nova.append(linha.copy())

    for equipa in range(1, n + 1):

        posicao, vizinhos = melhor_posicao(nova)

        if posicao is None:
            print("No more containment needed.")
            break

        l, c = posicao

        nova[l][c] = -1

        for vl, vc in vizinhos:
            nova[vl][vc] = -1

        total = len(vizinhos) + 1

        print(f"Team {equipa} at ({l}, {c}): "
              f"{total} cells contained")

    print("\nFinal matrix:")
    matrix_display(nova)

    print("\nRisk map:")
    tarefa_3_mapa_risco(nova)
