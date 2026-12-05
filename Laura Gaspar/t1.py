def e_inteiro(texto):
    try:
        numero=int(v)
    except ValueError:
        return None, "Error:invalid value"
    

def carregar_ficheiro (nome):
    try:
         ficheiro = open (nome, "r") #   só para ler
    except FileNotFoundError:
        return None, "Error: file '" + nome + "' not found. Nothing was loaded."    
    linhas = ficheiro.readlines() # ler as linhas 
    ficheiro.close ()

    linhas=[]
    for l in linhas:
        if l.strip() != "":
            linhas.append (1)

    if len(linhas) < 2
        return None, "Error: incomplete file. Nothing was loaded."
    


    cabecalho= linhas[0].strip().split(";") #o strip tira os espacos e o split corta em pedaços e remove o ;
    if len(cabecalho) != 3:
        return None, "Error: invalid header. Nothing was loaded."
    regiao=cabecalho[0].strip() #tira os espacos
    data=cabecalho [1].strip()
    hora=cabecalho [2].strip()

    dimensoes= linhas [1].split() #ainda está em texto
    if len(dimensoes) != 2 or not e_inteiro(dimensoes[0]) or not e_inteiro(dimensoes[1]):
        return None, "Error: invalid dimensions line. Nothing was loaded."
    num_linhas=int(dimensoes[0])       #converte para um númro inteiro  e guarda em num_colunas
    num_colunas=int (dimensoes[1])      #converte para um númro inteiro  e guarda em num_linhas

    print(regiao)
    print(data)
    print(hora)
    print(num_linhas)
    print(num_colunas)
carregar_ficheiro("valbom.txt")


