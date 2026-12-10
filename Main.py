
import os
import sys

base_dir = os.path.dirname(os.path.abspath(__file__))

for pasta in ["Alexandre Boretsky", "João Dias", "Laura Gaspar", "Rodrigo Vieira"]:
    caminho = os.path.join(base_dir, pasta)
    if caminho not in sys.path:
        sys.path.append(caminho)

from t1 import carregar_ficheiro
from t3 import tarefa_3_mapa_risco
from t6 import tarefa_6_firebreak
from t8 import tarefa_propagacao


def main():
    dados = None

    while True:
        print("\n=== MENU ===")
        print("1 - Carregar ficheiro (T1)")
        print("3 - Mapa de risco (T3)")
        print("6 - Corta-fogos naturais (T6)")
        print("8 - Propagacao do fogo - 1 passo (T8)")
        print("0 - Sair")

        opcao = input("Escolhe uma opcao: ").strip()

        if opcao == "1":
            nome = input("Ficheiro (ex: valbom.txt): ").strip()
            dados, erro = carregar_ficheiro(nome)

            if erro:
                print(erro)
            else:
                _, regiao, data, hora = dados
                print("Carregado:", regiao, "|", data, "|", hora)

        elif opcao == "3":
            print("ENTREI NA T3")

            if dados is None:
                print("Error: no file loaded yet.")
            else:
                print("Matriz recebida:", dados[0])
                tarefa_3_mapa_risco(dados[0])

        elif opcao == "6":
            print("ENTREI NA T6")

            if dados is None:
                print("Error: no file loaded yet.")
            else:
                print("Matriz recebida:", dados[0])
                tarefa_6_firebreak(dados[0])

        elif opcao == "8":
            if dados is None:
                print("Error: no file loaded yet.")
            else:
                tarefa_propagacao(dados)

        elif opcao == "0":
            print("A sair...")
            break

        else:
            print("Opcao invalida.")


if __name__ == "__main__":
    main()
