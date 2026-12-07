# Mini-Git Diff: Comparador Inteligente de Código (Patience Diff)

**Conteúdo da Disciplina**: Algoritmos (Programação Dinâmica)<br>

## Alunos

Link para a gravação: https://youtu.be/XgSLZz1yt58

| Matrícula | Aluno |
| -- | -- |
| 232003661 | João Pedro Araújo de Freitas Lyra |
| 222033952 | Cristiano Borges de Morais |

## Sobre

Um motor de comparação de versões de código inspirado no modo `git diff --patience`, construído para demonstrar a aplicação prática de dois algoritmos de **Programação Dinâmica** em sistemas reais de controle de versão.

A ideia central é resolver a limitação dos comparadores de texto tradicionais: quando uma função inteira é movida de lugar ou há muitas linhas repetidas (como chaves `}`, `return` ou linhas em branco), algoritmos ingénuos acabam gerando *diffs* confusos e desalinhados. Para resolver isso, o projeto encadeia dois métodos de Programação Dinâmica, cada um atacando uma etapa do problema:

| Método | Algoritmo | O que faz | Contexto Real |
| -- | -- | -- | -- |
| 1 | **LIS (*Longest Increasing Subsequence*)** | Encontra linhas únicas em comum e extrai a maior subsequência crescente como "âncoras" fixas | Indexação estrutural / Patience Diff |
| 2 | **Alinhamento de Sequências (Distância de Edição / Needleman-Wunsch)** | Alinha linha por linha os trechos divergentes entre uma âncora e outra usando uma matriz DP | Controle de versão / Bioinformática |

**Como os dois se encaixam.** Eles formam um *pipeline* de refinamento em duas fases. O primeiro algoritmo (**LIS**) analisa ambos os arquivos, descarta linhas repetidas e identifica quais linhas únicas mantiveram sua ordem relativa, travando-as como âncoras estruturais. Essas âncoras dividem um arquivo grande em vários subproblemas menores e independentes. O segundo algoritmo (**Alinhamento DP**), então, preenche apenas as lacunas entre cada par de âncoras consecutivas, calculando o caminho mínimo de inserções e remoções. É a estabilidade estrutural do primeiro que garante a precisão e legibilidade do segundo.

**A Interface** funciona como um visualizador didático interativo. Além do painel estilo `git diff` colorido, ela expõe em tempo real o vetor `dp[]` das âncoras do LIS e todas as matrizes de Programação Dinâmica com o caminho ótimo de *backtracking* destacado em azul.

## Screenshots

**1. Detecção de Âncoras Únicas (LIS)**
A tabela exibe apenas as linhas que ocorrem uma única vez em cada versão, seus índices relativos e o cálculo do vetor `dp[]`. As linhas em dourado formam a Maior Subsequência Crescente e atuam como âncoras imutáveis.

![Tabela LIS e Ancoras](docs/01-lis-ancoras.png)

**2. Matrizes de Alinhamento entre Âncoras (Programação Dinâmica)**
Para cada intervalo entre âncoras, o sistema constrói a matriz de custo mínimo e destaca em azul o caminho reconstruído pelo *backtracking* (diagonais para *match*, cima para remoção e esquerda para inserção).

![Matriz de Alinhamento DP](docs/02-matriz-dp.png)

**3. Resultado Final (`git diff`)**
Mesmo quando blocos inteiros de código são reordenados, o algoritmo preserva a estrutura das funções principais e aponta exatamente o que foi removido (`-`) ou adicionado (`+`).

![Resultado Final Diff](docs/03-resultado-diff.png)

## Estrutura do repositório

```
├── main.py                    # ponto de entrada: sobe o servidor local
├── patience_diff/             # algoritmos (sem dependência da interface)
│   ├── lis_anchors.py         # Etapa 1: LIS sobre as linhas únicas → âncoras
│   ├── dp_alignment.py        # Etapa 2: alinhamento por PD entre âncoras
│   └── pipeline.py            # junta as duas etapas (executar_patience_diff)
├── web/
│   ├── server.py              # servidor HTTP (GET / e POST /api/diff)
│   └── index.html             # visualizador (tabela LIS, matrizes DP e diff)
├── tests/                     # testes unitários (unittest, biblioteca padrão)
├── docs/                      # imagens usadas neste README
└── .github/workflows/         # roda os testes a cada push (GitHub Actions)
```

## Os algoritmos

### Etapa 1: LIS (âncoras)

1. Guarda só as linhas que aparecem **exatamente uma vez** em A e **exatamente uma vez** em B. Linhas como `}`, `return` ou linhas em branco ficam de fora.
2. Percorre essas linhas na ordem de A, anotando a posição de cada uma em B (`idx_b`).
3. Calcula a **Maior Subsequência Crescente** sobre os `idx_b`:
   `dp[i] = 1 + max(dp[j])` para todo `j < i` com `idx_b[j] < idx_b[i]`, guardando `anterior[i]` para o *backtracking*.
4. As linhas da subsequência são as **âncoras**: estão nos dois arquivos, na mesma ordem relativa.

**Complexidade:** O(k²) de tempo e O(k) de espaço, com k = número de linhas únicas em comum.

### Etapa 2: Alinhamento por Programação Dinâmica

Para cada trecho entre duas âncoras consecutivas, com `m` linhas em A e `n` em B:

- `dp[i][0] = i`, `dp[0][j] = j`
- se `a[i] == b[j]`: `dp[i][j] = dp[i−1][j−1]` (linha igual, custo 0)
- senão: `dp[i][j] = 1 + min(dp[i−1][j], dp[i][j−1])` (remoção ↑ ou inserção ←)

O *backtracking* parte de `dp[m][n]` e volta até `dp[0][0]`, gerando as operações `igual`, `remover` e `inserir`. Em caso de empate, as remoções saem antes das inserções, como no `git diff`.

**Complexidade:** O(m·n) de tempo e espaço por trecho. Como as âncoras quebram o arquivo em pedaços pequenos, a soma fica bem menor do que alinhar os dois arquivos inteiros.

## Instalação

**Linguagem**: Python 3.8+ (Backend/Algoritmos), HTML5, CSS3, JavaScript Vanilla (Visualizador)<br>
**Framework**: Nenhum. O projeto usa só a biblioteca padrão do Python (`http.server`, `collections`, `json`, `unittest`), sem dependências externas.<br>

### Como executar

```bash
git clone https://github.com/projeto-de-algoritmos-2026/G03_Programacao_Dinamica_PA-26.2.git
cd G03_Programacao_Dinamica_PA-26.2
python main.py
```

O servidor sobe em `http://localhost:8000` e abre a interface no navegador. Opções:

```bash
python main.py --porta 9000         # usa outra porta
python main.py --sem-navegador      # não abre o navegador sozinho
```

### Como rodar os testes

```bash
python -m unittest -v
```

Os testes conferem, entre outras coisas:

- **LIS:** o exemplo resolvido em aula (2 17 23 18 11 4 14 8 5 19 16) e a comparação com uma força bruta em casos aleatórios.
- **Alinhamento:** o custo é sempre `m + n − 2·LCS`, e as operações reconstroem exatamente os dois blocos.
- **Pipeline:** o diff final reconstrói os arquivos A e B em centenas de casos aleatórios.
- **Servidor:** a página inicial, a rota `/api/diff` e as respostas de erro (400 e 404).

## Uso

1. Cole a versão original no campo **Arquivo A** e a versão modificada no **Arquivo B**.
2. Clique em **Executar Patience Diff**.
3. Confira as três saídas:
   - a tabela da **LIS**, com as âncoras em dourado;
   - as **matrizes de alinhamento**, com o caminho ótimo em azul;
   - o **diff final**: `⚓` para âncora, `-` para linha removida e `+` para linha adicionada.
