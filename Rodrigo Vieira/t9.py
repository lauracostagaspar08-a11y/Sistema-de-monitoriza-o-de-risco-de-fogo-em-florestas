# Tarefa 9: Full Simulation (simulação completa do fogo)
# Autor: Rodrigo Vieira
# Usa o passo de propagação da tarefa 8 (Laura) e repete-o até nada mudar.

from t8 import cel_a_arder, propagar_fogo, mostrar_mapa


def contar_a_arder(a_arder):
    # conta quantas células estão a arder (True)
    total = 0
    for linha in a_arder:
        for celula in linha:
            if celula:
                total = total + 1
    return total


def contar_combustiveis(matriz):
    # conta as células combustíveis (todas as que não são -1)
    total = 0
    for linha in matriz:
        for valor in linha:
            if valor != -1:
                total = total + 1
    return total


def simular_ate_parar(matriz, linha, coluna, vento):
    # Faz passos de propagação até o fogo deixar de crescer.
    # Devolve a matriz de células a arder e o número de passos que mudaram algo.
    # (Esta função também pode ser usada na tarefa 16.)
    a_arder = cel_a_arder(len(matriz), len(matriz[0]))
    a_arder[linha][coluna] = True

    passos = 0
    mudou = True
    while mudou:
        novo = propagar_fogo(matriz, a_arder, vento)
        # as células só podem começar a arder (nunca apagam),
        # por isso, se o número de células a arder não aumentou, nada mudou
        if contar_a_arder(novo) > contar_a_arder(a_arder):
            passos = passos + 1
            a_arder = novo
        else:
            mudou = False

    return a_arder, passos


def pedir_ignicao_e_vento(matriz):
    # Pede a célula de ignição e o vento. Devolve (linha, coluna, vento)
    # ou None se algum dado for inválido (a mensagem de erro já é mostrada aqui).
    try:
        linha = int(input("Ignition row: "))
        coluna = int(input("Ignition column: "))
    except ValueError:
        print("Error: the ignition position must be two integers.")
        return None

    if linha < 0 or linha >= len(matriz) or coluna < 0 or coluna >= len(matriz[0]):
        print("Error: the ignition cell is outside the matrix.")
        return None
    if matriz[linha][coluna] == -1:
        print("Error: the ignition cell must be combustible.")
        return None

    vento = input("Wind from (N, S, E, W): ").strip().upper()
    if vento != "N" and vento != "S" and vento != "E" and vento != "W":
        print("Error: the wind direction must be N, S, E or W.")
        return None

    return linha, coluna, vento


def tarefa_simulacao_completa(dados):
    # Tarefa 9: simula o fogo até parar e mostra o resultado
    if dados == None:
        print("Error: no file loaded yet.")
        return

    matriz = dados[0]

    pedido = pedir_ignicao_e_vento(matriz)
    if pedido == None:
        return
    linha, coluna, vento = pedido

    a_arder, passos = simular_ate_parar(matriz, linha, coluna, vento)

    # percentagem de células combustíveis que arderam (inclui a ignição)
    percentagem = contar_a_arder(a_arder) * 100 / contar_combustiveis(matriz)

    print("Steps that changed something: " + str(passos))
    print(f"Combustible cells burned: {percentagem:.2f}%")
    print("Final map:")
    mostrar_mapa(matriz, a_arder)


#from t1 import carregar_ficheiro
#dados, erro = carregar_ficheiro("valbom.txt")
#tarefa_simulacao_completa(dados)
