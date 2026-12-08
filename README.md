# Sistema-de-monitoriza-o-de-risco-de-fogo-em-florestas
Aplicação de consola em Python para monitorização, análise e simulação de risco de incêndio florestal a partir de grelhas de dados regionais (cenário ANEPC / ICNF). Desenvolvido no âmbito da unidade curricular de Algoritmia e Programação (2026/2027).



# 🔥 Forest Fire Risk Monitoring (AP 2026)

Aplicação de consola em Python para monitorização, análise e simulação de risco de incêndio florestal a partir de grelhas de dados regionais (cenário ANEPC / ICNF).

Desenvolvido no âmbito da unidade curricular de **Algoritmia e Programação** (2026/2027).

---

## 👥 Grupo e Distribuição de Tarefas

| Membro | Nº de Aluno | Tarefas  |
| :--- | :---: | :--- | 
| **Laura Gaspar**  | `[Nº 55546]` | 1 (Load), 8 (Fire Spread - 1 step),13 (Report File), 16 (Firebreak Test) |
| **Alexandre Boretsky**  | `[Nº55636] ` | 2 (Display), 5 (Statistics), 10 (Multi-day Evolution), 14 (Firefighting Teams) |
| **João Dias**  | `[Nº 56288.]` | 3 (Risk Map), 7 (Watchtower), 6 (Firebreak Candidates), 11 (Evacuation Route) |
| **Rodrigo vieira**  | `[Nº55276]` | 4 (Weather Adjustment), 9 (Full Simulation), 12 (Fuel Clusters), 15 (Safest Crossing Route)|


---

## ⚙️ Requisitos e Execução

* **Python 3.10+** (apenas biblioteca standard — não requer instalação de pacotes externos).

Para arrancar o programa a partir da pasta do código:

```bash
python main.py
```

*(Em Linux/macOS, usar `python3 main.py`.)*

Ao executar, surge um menu interativo com as opções **1 a 16** e **0** para sair. Todas as tarefas que dependem de dados exigem que um ficheiro válido seja carregado primeiro através da opção **1** (à exceção da opção **10**, que lê diretamente uma pasta de ficheiros).

---

## 📂 Estrutura do Projeto

O código está modularizado por responsabilidade e **não utiliza variáveis globais** — o estado atual (`header` e `matrix`) é gerido dentro da função `main()` e passado por parâmetro às funções.

```text
Code/
├── main.py                # Menu principal e gestão de estado (sem globais)
├── utils.py               # Funções auxiliares partilhadas (níveis de risco, leitura de coordenadas, cópia de matrizes)
├── io_tasks.py            # Tarefas 1, 2, 3, 10 e 13 (leitura, visualização e exportação)
├── analysis_tasks.py      # Tarefas 4, 5, 6 e 7 (ajustes, estatísticas e análise espacial)
├── simulation_tasks.py    # Tarefas 8, 9, 14 e 16 (propagação de incêndio e combate)
├── graph_tasks.py         # Tarefas 11, 12 e 15 (evacuação, clusters e travessia segura)
├── data/                  # Ficheiros de teste (ex.: Valbom.txt, pasta Evolucao_Valbom/)
└── README.md              # Este ficheiro
```

---

## 📄 Formato dos Ficheiros de Entrada

Os ficheiros `.txt` devem seguir estritamente esta estrutura:

1. **Cabeçalho:** `Região; AAAA/MM/DD; HH:MM` (separado por ponto e vírgula).
2. **Dimensões:** `linhas colunas` (dois inteiros positivos).
3. **Matriz:** uma linha por fila da grelha, com inteiros separados por um ou mais espaços. O valor `-1` representa terreno não combustível (ex.: rios, estradas) e é o único valor negativo permitido.

Exemplo (`Valbom.txt`):

```text
Valbom; 2026/07/14; 15:30
6 8
12 18 25 -1 67 88 72 80
8 14 33 -1 75 90 78 75
5 11 38 22 81 85 67 68
9 -1 -1 -1 -1 28 -1 -1
6 13 35 58 62 77 41 19
3 7 21 44 69 83 55 26
```

Se o ficheiro contiver dimensões inconsistentes, valores não inteiros ou valores negativos diferentes de `-1`, o programa apresenta uma mensagem de erro descritiva e mantém os dados previamente carregados intactos.

---

## 🌡️ Classificação de Risco

| Índice | Nível | Letra (Mapa de Risco) | Símbolo (Relatório - Tarefa 13) |
| :---: | :--- | :---: | :---: |
| `-1` | Não combustível | `.` | `~` |
| `0 – 19` | Low (Baixo) | `L` | `.` |
| `20 – 39` | Moderate (Moderado) | `M` | `:` |
| `40 – 59` | High (Elevado) | `H` | `+` |
| `60 – 79` | Very high (Muito elevado) | `V` | `*` |
| `≥ 80` | Maximum (Máximo) | `X` | `#` |

---

## 🛠️ Funcionalidades Implementadas

### Obrigatórias
1. **Load:** Carrega e valida um ficheiro de dados sem variáveis globais.
2. **Display:** Imprime a matriz alinhada à direita em colunas de largura uniforme (`--` para células `-1`).
3. **Risk Map:** Converte e exibe a grelha com os respetivos níveis de risco (`L`, `M`, `H`, `V`, `X`, `.`).
4. **Weather Adjustment:** Aplica um ajuste percentual `p` às células combustíveis (modificando a matriz em memória) com arredondamento simétrico (`0.5` para cima) e limite inferior `0`.
5. **Statistics:** Calcula percentagens por nível, média e valor máximo (primeira ocorrência em ordem *row-major*) apenas sobre células combustíveis.
... (24 linhas)