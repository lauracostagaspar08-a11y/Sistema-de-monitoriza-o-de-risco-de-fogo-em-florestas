
import os
import sys


def configurar_caminhos():
    base_dir = os.path.dirname(os.path.abspath(__file__))

    for pasta in ["Alexandre Boretsky", "João Dias",
                  "Laura Gaspar", "Rodrigo Vieira"]:

        caminho = os.path.join(base_dir, pasta)

        if caminho not in sys.path:
            sys.path.append(caminho)


def main():
    configurar_caminhos()

    from t1 import carregar_ficheiro
    from t2 import matrix_display
    from t3 import tarefa_3_mapa_risco
    from t4 import tarefa_ajuste_meteorologico
    from t5 import estatisticas
    from t6 import tarefa_6_firebreaks
    from t7 import tarefa_7_torre_vigia
    from t8 import tarefa_propagacao
    from t9 import tarefa_simulacao_completa
    from t10 import evolucao_multidia
    from t11 import tarefa_11_rota_evacuacao
    from t12 import tarefa_clusters
    from t13 import tarefa_13_relatorio
    from t14 import tarefa_equipas
    from t15 import tarefa_travessia
    from t16 import tarefa_16_corta_fogo

    dados = None

    while True:
        print("\n========== MENU ==========")
        print("1 - Load File (T1)")
        print("2 - Display Matrix (T2)")
        print("3 - Risk Map (T3)")
        print("4 - Weather Adjustment (T4)")
        print("5 - Statistics (T5)")
        print("6 - Natural Firebreaks (T6)")
        print("7 - Watchtower Placement (T7)")
        print("8 - Fire Spread - 1 Step (T8)")
        print("9 - Full Simulation (T9)")
        print("10 - Multi-day Evolution (T10)")
        print("11 - Evacuation Route (T11)")
        print("12 - Fuel Clusters (T12)")
        print("13 - Report File (T13)")
        print("14 - Firefighting Teams (T14)")
        print("15 - Safest Crossing Route (T15)")
        print("16 - Firebreak Test (T16)")
        print("0 - Exit")
        print("==========================")

        opcao = input("Choose an option: ").strip()

        if opcao == "1":
            nome = input("Filename (ex: valbom.txt): ").strip()
            novos_dados, erro = carregar_ficheiro(nome)

            if erro:
                print(erro)
            else:
                dados = novos_dados
                matriz, regiao, data, hora = dados

                print(f"Loaded '{regiao}' ({data} {hora}), "
                      f"{len(matriz)} x {len(matriz[0])} cells.")

        elif opcao == "0":
            print("Exiting...")
            break

        elif opcao == "10":
            pasta = input("Folder: ").strip()

            try:
                evolucao_multidia(pasta)
            except (OSError, ValueError, IndexError) as erro:
                print("Error:", erro)

        elif opcao not in ["2", "3", "4", "5", "6", "7", "8",
                           "9", "11", "12", "13", "14", "15", "16"]:
            print("Invalid option.")

        elif dados is None:
            print("Error: no file loaded yet.")

        elif opcao == "2":
            matrix_display(dados[0])

        elif opcao == "3":
            tarefa_3_mapa_risco(dados[0])

        elif opcao == "4":
            tarefa_ajuste_meteorologico(dados)

        elif opcao == "5":
            estatisticas(dados[0])

        elif opcao == "6":
            tarefa_6_firebreaks(dados[0])

        elif opcao == "7":
            tarefa_7_torre_vigia(dados[0])

        elif opcao == "8":
            tarefa_propagacao(dados)

        elif opcao == "9":
            tarefa_simulacao_completa(dados)

        elif opcao == "11":
            tarefa_11_rota_evacuacao(dados[0])

        elif opcao == "12":
            tarefa_clusters(dados)

        elif opcao == "13":
            tarefa_13_relatorio(dados)

        elif opcao == "14":
            tarefa_equipas(dados)

        elif opcao == "15":
            tarefa_travessia(dados)

        elif opcao == "16":
            tarefa_16_corta_fogo(dados)


if __name__ == "__main__":
    main()
