# Relatório — Atividade Final de AED II

**Projeto:** Rede Social Simplificada  
**Integrantes:** Ricardo Rockenbach Mascarenhas e Miguel Rosa da Cunha  
**Linguagem:** Python

## 1. O que foi desenvolvido

Neste trabalho desenvolvemos as funcionalidades de uma rede social usando os dados fornecidos pelo professor: 2.000 usuários, 15.000 relacionamentos e 20.000 publicações.

Foram implementadas as seguintes consultas:

- **BUSCAR:** encontra um usuário e mostra seus dados, quantidade de pessoas que segue, seguidores e publicações.
- **SUGERIR:** recomenda pessoas que o usuário ainda não segue, considerando as conexões em comum.
- **COMUNIDADES:** identifica os grupos de usuários conectados e conta quantos estão isolados.
- **POSTS_ENTRE:** lista as publicações de um período, em ordem cronológica.
- **TOP_SEGUIDOS** e **TOP_CURTIDOS:** mostram os usuários com mais seguidores e as publicações com mais curtidas.
- **RANKING:** organiza os usuários pelo engajamento, calculado por seguidores × 2 + total de curtidas nas publicações.

Também foi implementada a execução das consultas pelo terminal, com opção de saída em JSON e limite configurável para o ranking.

## 2. Organização dos arquivos

Separamos o código em arquivos para deixar cada estrutura com sua própria responsabilidade:

| Arquivo | O que faz |
|---|---|
| `py/main.py` | Recebe e valida os comandos, carrega os dados e apresenta os resultados. |
| `py/aedlib.py` | Faz a leitura dos arquivos CSV. |
| `py/tabela_hash.py` | Implementa a tabela hash usada na busca de usuários. |
| `py/grafo.py` | Representa os relacionamentos e realiza as sugestões e a busca por comunidades. |
| `py/heap.py` | Implementa a heap utilizada para selecionar os maiores valores. |
| `py/arvore_avl.py` | Implementa a árvore AVL usada nas consultas por data. |
| `py/ranking.py` | Calcula o engajamento e organiza o ranking utilizando o algoritmo Merge Sort. |
| `py/util.py` | Faz a validação do argumento --json e tratamento de argumentos inválidos |

Os arquivos `usuarios.csv`, `seguidores.csv` e `posts.csv` contêm os dados utilizados nas consultas.

## 3. Como as estruturas foram utilizadas

Na **tabela hash**, usamos a soma dos códigos dos caracteres do nome de usuário para calcular sua posição. O tamanho da tabela é definido com base na quantidade de usuários, considerando uma ocupação aproximada de 70%. Quando ocorre uma colisão, escolhemos a **sondagem linear** por sua implementação mais simples. Quando uma posição já está ocupada, a tabela procura sequencialmente a próxima posição disponível.

No **grafo**, escolhemos a lista de adjacência. Cada usuário possui uma lista com as pessoas que segue. Essa relação é direcionada. Para encontrar as comunidades, consideramos as ligações nos dois sentidos e usamos a busca em largura (BFS).

Na **árvore AVL**, cada nó representa uma data e guarda as publicações daquele dia. As rotações ajudam a manter a árvore balanceada, e a consulta por período verifica apenas os ramos que podem conter datas dentro do intervalo.

A **heap** utilizada é de máximo, porque precisamos encontrar primeiro o maior número de conexões, seguidores ou curtidas. Já no **ranking**, escolhemos o Merge Sort para ordenar os usuários pelo engajamento, do maior para o menor. Em caso de empate, usamos a ordem alfabética do nome de usuário.

## 4. Complexidade

A tabela apresenta uma visão geral das operações principais:

| Funcionalidade | Noção básica |
|---|---|
| `BUSCAR` | A busca na tabela hash costuma ser O(1) em média. O comando também percorre os relacionamentos e posts para calcular as informações exibidas. |
| `SUGERIR` | O processamento depende das conexões do usuário e dos candidatos encontrados. A heap organiza os candidatos com operações de O(log n). |
| `COMUNIDADES` | A BFS percorre os usuários e seus relacionamentos: O(V + E). |
| `POSTS_ENTRE` | A AVL mantém as datas organizadas; buscar uma data tem custo aproximado de O(log n), além dos posts encontrados. |
| `TOP_SEGUIDOS` e `TOP_CURTIDOS` | A heap permite inserir e remover elementos em O(log n). |
| `RANKING` | O Merge Sort organiza os usuários em O(n log n). |

## 5. Execução pelo terminal

As consultas podem ser executadas diretamente pelo terminal. No PowerShell há necessidade do uso de Aspas no nome de usuário, em função do @. A ajuda apresenta os parâmetros e exemplos de utilização:

```powershell
python .\py\main.py ajuda
python .\py\main.py buscar "@zeca_mendes"
python .\py\main.py sugerir "@zeca_mendes" 5
python .\py\main.py comunidades
python .\py\main.py posts-entre 2025-09-01 2025-09-30
python .\py\main.py top-seguidos 10
python .\py\main.py top-curtidos 10
python .\py\main.py ranking --limite 20
```

A opção `--json` pode ser acrescentada aos comandos para apresentar o resultado em JSON. Por exemplo:

```powershell
python .\py\main.py buscar "@zeca_mendes" --json
python .\py\main.py posts-entre 2025-09-01 2025-09-30 --json
python .\py\main.py ranking --limite 5 --json
```

O `RANKING` apresenta 20 usuários por padrão. A opção `--limite` permite escolher outra quantidade. A interface também verifica parâmetros ausentes, valores inválidos e opções desconhecidas, retornando código diferente de zero em caso de erro.

| Comando | Exemplo | Saída obtida nos testes |
|---|---|---|
| `BUSCAR` | `buscar "@zeca_mendes"` | ID 15; 7 seguindo; 11 seguidores; 10 publicações. |
| `SUGERIR` | `sugerir "@zeca_mendes" 5` | Primeira sugestão: `@diego_rocha`, com 2 conexões em comum; foram exibidas cinco sugestões. |
| `COMUNIDADES` | `comunidades` | 76 comunidades e 58 usuários isolados. |
| `POSTS_ENTRE` | `posts-entre 2025-09-01 2025-09-30` | 903 publicações; primeira ID 1 e última ID 19311. Todas são listadas em ordem cronológica. |
| `TOP_SEGUIDOS` | `top-seguidos 3` | Primeiro: `@nicolas_mendes`, com 110 seguidores. |
| `TOP_CURTIDOS` | `top-curtidos 3` | Primeiro: post ID 7571, com 2.988 curtidas. |
| `RANKING` | `ranking --limite 3` | Primeiro: `@zeca_pinto`, com engajamento 3.012. |

## 6. Testes realizados

Foram executados testes com os dados fornecidos e também com entradas de borda:

| Teste | Resultado obtido |
|---|---|
| Carregamento dos CSVs | 2.000 usuários, 15.000 relacionamentos e 20.000 posts carregados. |
| Busca por `"@zeca_mendes"` | Usuário encontrado: ID 15, segue 7 pessoas, tem 11 seguidores e 10 publicações. |
| Busca por usuário inexistente | O programa informa que o usuário não foi encontrado e retorna código 1. |
| Usuário isolado `"@mariana_gomes"` | ID 77, não segue ninguém e não possui seguidores. O usuário possui 13 publicações. |
| `sugerir "@zeca_mendes" 1000` | Foram apresentadas as 40 sugestões disponíveis, sem erro. |
| `sugerir "@zeca_mendes" abc` | O programa informa que K deve ser inteiro e retorna código 1. |
| `comunidades` | Foram encontradas 76 comunidades e 58 usuários isolados. |
| Posts de `2025-09-01` até `2025-09-30` | Foram encontrados e listados 903 posts. O primeiro é o ID 1 e o último é o ID 19311. |
| Intervalo de `2030-01-01` até `2030-01-05` | Nenhuma publicação encontrada; o comando retorna zero. |
| Intervalo com datas invertidas | O programa apresenta mensagem de erro e retorna código 1. |
| `top-seguidos 3000` | Retornou os 2.000 usuários disponíveis, sem erro. |
| `top-curtidos 25000` | Retornou as 20.000 publicações disponíveis, sem erro. |
| `ranking --limite 5` | O programa apresentou os cinco primeiros colocados. |
| `ranking --limite abc` | O programa informa que o limite é inválido e retorna código 1. |
| Opção `--json` | Os sete comandos produziram JSON válido nos testes. |


Também verificamos o balanceamento da AVL, que apresentou altura 11 com os dados do projeto, e conferimos os resultados principais de hash, heap, comunidades e ranking.

## 7. Considerações finais

Com este trabalho conseguimos praticar as estruturas estudadas e entender melhor onde cada uma pode ser utilizada. As consultas foram implementadas com as estruturas solicitadas e testadas com os dados fornecidos, incluindo casos de borda. A interface de terminal também permite executar as consultas, consultar a ajuda e obter os resultados em JSON.
