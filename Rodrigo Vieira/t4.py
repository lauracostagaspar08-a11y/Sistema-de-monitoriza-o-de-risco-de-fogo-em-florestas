# Tarefa 4: Weather Adjustment (ajuste meteorológico)
# Autor: Rodrigo Vieira

from t2 import matrix_display          # tarefa 2 (Alexandre): mostra a matriz
from t3 import tarefa_3_mapa_risco     # tarefa 3 (João): mostra o mapa de risco


def ajustar_valor(valor, p):
    # Devolve o novo valor de uma célula combustível depois do ajuste de p %.
    # Conta: valor * (1 + p/100) = valor * (100 + p) / 100
    # Faz-se tudo com números inteiros para não haver erros de arredondamento
    # (ex.: 67 * 1.5 = 100.5 tem de dar 101).
    # Somar 50 e fazer a divisão inteira por 100 arredonda as metades para cima.
    produto = valor * (100 + p)
    novo = (produto + 50) // 100
    if novo < 0:  # o valor nunca pode ficar abaixo de 0
        novo = 0
    return novo


def aplicar_ajuste(matriz, p):
    # Altera a própria matriz (as tarefas seguintes usam os valores novos).
    # As células não combustíveis (-1) ficam iguais.
    for l in range(len(matriz)):
        for c in range(len(matriz[l])):
            if matriz[l][c] != -1:
                matriz[l][c] = ajustar_valor(matriz[l][c], p)


def tarefa_ajuste_meteorologico(dados):
    # Tarefa 4: pede a percentagem, ajusta a matriz e mostra o resultado
    if dados == None:
        print("Error: no file loaded yet.")
        return

    matriz = dados[0]

    try:
        p = int(input("Percentage: "))
    except ValueError:
        print("Error: the percentage must be an integer (e.g. 20 or -15).")
        return

    aplicar_ajuste(matriz, p)

    print("Adjustment of " + str(p) + "% applied.")
    matrix_display(matriz)
    print()
    print("Risk map:")
    tarefa_3_mapa_risco(matriz)


#from t1 import carregar_ficheiro
#dados, erro = carregar_ficheiro("valbom.txt")
#tarefa_ajuste_meteorologico(dados)
