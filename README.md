# Sistema de Monitorização de Risco de Fogo em Florestas

## 1. Descrição do Projeto

Aplicação de consola desenvolvida em Python para a monitorização, análise e simulação de risco de incêndio florestal a partir de matrizes de dados regionais (cenário ANEPC / ICNF).

Desenvolvido no âmbito da unidade curricular de Algoritmia e Programação (APROG), no ano letivo de 2026/2027.

O programa permite analisar níveis de risco, simular a propagação de incêndios, avaliar estratégias de prevenção e contenção, determinar percursos seguros e produzir relatórios.

---

## 2. Elementos do Grupo e Distribuição de Tarefas

| Elemento | Número de estudante | Tarefas |
|---|---|---|
| Laura Gaspar | 55546 | T1, T8, T13, T16 |
| Alexandre Boretsky | 55636 | T2, T5, T10, T14 |
| João Dias | 56288 | T3, T6, T7, T11 |
| Rodrigo Vieira | 55276 | T4, T9, T12, T15 |

---

## 3. Requisitos e Execução

### Requisitos

- Python 3.10 ou superior.
- Não é necessária a instalação de bibliotecas externas.
- Os ficheiros e pastas do projeto devem manter a sua organização original.

### Execução

Abrir um terminal na pasta que contém o ficheiro Main.py e executar:

```bash
python Main.py
```

Em Linux ou macOS, pode ser necessário utilizar:

```bash
python3 Main.py
```

Após a execução, é apresentado um menu interativo com as opções 1 a 16 e a opção 0 para terminar o programa.

Antes de executar as funcionalidades que dependem de uma matriz, é necessário carregar um ficheiro válido através da opção 1.

A opção 10 constitui uma exceção, uma vez que recebe diretamente uma pasta com ficheiros de medições.

---

## 4. Estrutura do Projeto

O código encontra-se modularizado em 16 ficheiros Python, organizados em pastas correspondentes aos elementos do grupo.

```text
Code/
├── Main.py
├── Alexandre Boretsky/
│   ├── t2.py
│   ├── t5.py
│   ├── t10.py
│   └── t14.py
├── João Dias/
│   ├── t3.py
│   ├── t6.py
│   ├── t7.py
│   └── t11.py
├── Laura Gaspar/
│   ├── t1.py
│   ├── t8.py
│   ├── t13.py
│   └── t16.py
├── Rodrigo Vieira/
│   ├── t4.py
│   ├── t9.py
│   ├── t12.py
│   └── t15.py
├── valbom.txt
└── README.md
```

O ficheiro Main.py é responsável pela apresentação do menu, integração dos módulos e gestão dos dados carregados.

O estado atual do programa é armazenado na variável local `dados`, dentro da função `main()`.

Esta variável contém:

- Matriz de valores de risco.
- Nome da região.
- Data da medição.
- Hora da medição.

Os dados são transmitidos às diferentes funcionalidades através de parâmetros, evitando a utilização de variáveis globais para a gestão do estado do programa.

---

## 5. Formato dos Ficheiros de Entrada

Os ficheiros de entrada devem possuir a extensão `.txt` e respeitar a seguinte estrutura:

1. Cabeçalho com o nome da região, data e hora, separados por ponto e vírgula.
2. Dimensões da matriz, representadas por dois números inteiros positivos.
3. Valores inteiros da matriz, separados por espaços.

O valor -1 representa uma célula não combustível, como uma estrada ou um rio, sendo o único valor negativo permitido.

### Exemplo: valbom.txt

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

O programa verifica a estrutura do ficheiro, a quantidade de linhas e colunas e a validade dos valores numéricos.

Caso seja identificado um erro durante o carregamento, é apresentada uma mensagem de erro e os dados anteriormente carregados são preservados.

---

## 6. Classificação dos Níveis de Risco

| Valor | Nível de risco | Letra | Símbolo no relatório |
|---|---|---|---|
| -1 | Não combustível | . | ~ |
| 0 a 19 | Low (Baixo) | L | . |
| 20 a 39 | Moderate (Moderado) | M | : |
| 40 a 59 | High (Elevado) | H | + |
| 60 a 79 | Very High (Muito elevado) | V | * |
| 80 ou superior | Maximum (Máximo) | X | # |

A classificação é realizada através da função `nivel_risco()`, definida na T3 e reutilizada em diversos módulos do programa.

---

## 7. Funcionalidades

### T1 — Load File

Carrega e valida um ficheiro de texto com os dados de uma região florestal, armazenando a matriz e as informações associadas à medição.

### T2 — Display Matrix

Apresenta os valores numéricos da matriz, utilizando o símbolo `--` para representar as células não combustíveis.

### T3 — Risk Map

Converte os valores numéricos da matriz nos respetivos níveis de risco, facilitando a interpretação dos dados.

### T4 — Weather Adjustment

Aplica um ajuste percentual aos valores das células combustíveis, simulando a influência das condições meteorológicas.

Os valores são arredondados para números inteiros, respeitando o limite inferior de zero. As células não combustíveis permanecem inalteradas.

Esta funcionalidade modifica a matriz em memória.

### T5 — Statistics

Calcula a distribuição percentual dos níveis de risco, a média dos valores das células combustíveis e o valor máximo, indicando a sua localização.

### T6 — Natural Firebreaks

Identifica potenciais corta-fogos naturais na matriz, considerando as células não combustíveis.

### T7 — Watchtower Placement

Analisa diferentes zonas da matriz para determinar uma localização estratégica para a instalação de uma torre de vigilância.

### T8 — Fire Spread - 1 Step

Simula uma etapa de propagação do incêndio a partir de uma célula de ignição, considerando os níveis de risco das células vizinhas e a direção do vento.

### T9 — Full Simulation

Executa sucessivamente o algoritmo de propagação até que não existam novas células atingidas, calculando a extensão final do incêndio e a percentagem de células combustíveis atingidas.

### T10 — Multi-day Evolution

Carrega diferentes ficheiros de medições, organiza-os cronologicamente e compara a evolução dos níveis de risco.

Identifica também as três maiores variações de aumento entre a primeira e a última medição.

### T11 — Evacuation Route

Procura uma rota de evacuação a partir de uma localização indicada pelo utilizador, considerando as condições de segurança da região.

### T12 — Fuel Clusters

Identifica agrupamentos de células combustíveis conectadas entre si, considerando um nível mínimo de risco definido pelo utilizador.

### T13 — Report File

Gera um ficheiro de texto com as informações da região, a matriz numérica, o mapa simbólico e as estatísticas dos níveis de risco.

### T14 — Firefighting Teams

Seleciona posições estratégicas para a intervenção de equipas de combate, considerando a distribuição das células de risco elevado.

### T15 — Safest Crossing Route

Procura um percurso de travessia da região, minimizando o nível máximo de risco encontrado ao longo do percurso.

### T16 — Firebreak Test

Compara duas simulações de incêndio, com e sem um corta-fogo artificial, avaliando a eficácia da barreira na proteção de uma aldeia.

---

## 8. Modularização e Reutilização de Código

O projeto foi desenvolvido segundo uma abordagem modular, permitindo a divisão de responsabilidades e a reutilização de funções entre os diferentes elementos do grupo.

Exemplos de reutilização:

- A T3 disponibiliza a função `nivel_risco()`, utilizada por diversos módulos.
- A T4 reutiliza as funções de apresentação da matriz e do mapa de risco das tarefas T2 e T3.
- A T9 reutiliza o algoritmo de propagação desenvolvido na T8.
- A T10 reutiliza a função de carregamento de ficheiros da T1.
- A T11 reutiliza a função de criação de matrizes booleanas da T8.
- A T13 reutiliza as funções estatísticas da T5.
- A T16 reutiliza as funções de simulação completa e validação da ignição da T9.

Esta abordagem reduz a duplicação de código e facilita a manutenção e integração das funcionalidades.

---

## 9. Algoritmos e Estruturas de Dados

Durante o desenvolvimento do projeto foram utilizadas as seguintes técnicas:

- Matrizes bidimensionais.
- Listas e tuplos.
- Matrizes booleanas.
- Estruturas condicionais.
- Ciclos simples e aninhados.
- Funções com parâmetros e valores de retorno.
- Contadores e acumuladores.
- Algoritmos de pesquisa e ordenação.
- Análise de células vizinhas.
- Pesquisa de percursos.
- Cópias de matrizes.
- Leitura e escrita de ficheiros.
- Tratamento de exceções.

---

## 10. Instruções de Utilização

### Carregar uma matriz

1. Executar o ficheiro Main.py.
2. Selecionar a opção 1.
3. Introduzir o nome do ficheiro `valbom.txt`.
4. Aguardar a confirmação do carregamento.

### Visualizar a matriz e o mapa de risco

Selecionar a opção 2 para visualizar a matriz numérica ou a opção 3 para visualizar o mapa de risco.

### Aplicar um ajuste meteorológico

1. Selecionar a opção 4.
2. Introduzir uma percentagem inteira, positiva ou negativa.
3. Consultar a matriz atualizada e o respetivo mapa de risco.

### Simular a propagação do fogo

1. Selecionar a opção 8 ou 9.
2. Introduzir a linha e a coluna da célula de ignição.
3. Introduzir a direção de origem do vento: N, S, E ou W.
4. Consultar o resultado da simulação.

As coordenadas das células começam no índice 0.

### Analisar a evolução temporal

1. Criar uma pasta com pelo menos dois ficheiros de medições válidos.
2. Garantir que os ficheiros possuem as mesmas dimensões e correspondem à mesma região.
3. Selecionar a opção 10.
4. Introduzir o nome ou caminho da pasta.
5. Consultar os resultados da comparação.

### Gerar um relatório

1. Carregar um ficheiro através da opção 1.
2. Selecionar a opção 13.
3. Introduzir o nome do ficheiro de saída, por exemplo, `relatorio.txt`.
4. Consultar o ficheiro gerado.

### Testar um corta-fogo

1. Selecionar a opção 16.
2. Escolher R para uma linha ou C para uma coluna.
3. Introduzir o índice do corta-fogo.
4. Introduzir as coordenadas da ignição.
5. Introduzir a direção de origem do vento.
6. Introduzir as coordenadas da aldeia.
7. Consultar os resultados das duas simulações.

### Terminar o programa

Selecionar a opção 0 no menu principal.

---

## 11. Funcionalidades de Destaque

As funcionalidades T3 e T8 foram selecionadas como destaque devido à sua importância na estrutura do programa.

A T3 destaca-se pela reutilização da função de classificação dos níveis de risco, garantindo a consistência dos resultados entre diferentes módulos.

A T8 destaca-se pelo desafio lógico associado ao desenvolvimento do algoritmo de propagação e pela sua reutilização em funcionalidades mais complexas.

Estas funcionalidades demonstram a importância da modularização, da reutilização de código e da colaboração entre os elementos do grupo.

---

## 12. Principais Dificuldades

- Integração dos diferentes módulos num único programa.
- Gestão dos imports entre ficheiros de diferentes pastas.
- Compatibilização de funções desenvolvidas por diferentes elementos.
- Validação de dados introduzidos pelo utilizador.
- Controlo dos limites das matrizes.
- Preservação dos dados originais durante as simulações.
- Identificação e correção de erros durante a integração.
- Gestão e distribuição das responsabilidades do grupo.

---

## 13. Conclusão

O desenvolvimento deste projeto permitiu aplicar os conhecimentos adquiridos na unidade curricular de Algoritmia e Programação à resolução de um problema com relevância prática e ambiental.

A organização modular permitiu integrar diferentes funcionalidades, reutilizar algoritmos e desenvolver competências de programação, resolução de problemas e trabalho em equipa.

Projeto desenvolvido no âmbito de APROG — 2026/2027.