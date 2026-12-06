# Mini-Git Diff: Comparador Inteligente de Código (Patience Diff)

**Conteúdo da Disciplina**: Algoritmos (Programação Dinâmica)<br>

## Alunos

Link para a gravação: 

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

## Instalação

**Linguagem**: Python 3.8+ (Backend/Algoritmos), HTML5, CSS3, JavaScript Vanilla (Visualizador)<br>
**Framework**: Nenhum. O projeto utiliza exclusivamente a biblioteca padrão do Python (`http.server`, `collections`, `json`) para executar os algoritmos e servir a interface local, sem dependências externas.<br>

### Como executar

```bash
git clone <url-do-repositorio>
cd mini-git-diff
python main.py
```

O servidor iniciará em `http://localhost:8000` e abrirá a interface automaticamente no navegador.
