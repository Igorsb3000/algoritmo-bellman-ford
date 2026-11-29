# Algoritmo de Bellman-Ford em Python

Programa com menu que implementa o **Estudo Dirigido – Bellman-Ford**, da disciplina de **Teoria dos Grafos (UFRN)**. Ele mostra a criação do grafo direcionado e ponderado em lista de adjacência, o Bellman-Ford com passadas sucessivas e parada antecipada, a detecção de ciclos negativos alcançáveis, a reconstrução do caminho mínimo, a tabela de passadas, os testes de validação e o desafio sobre a ordem das arestas.

A estrutura segue a do projeto de Dijkstra, e a classe `Grafo` foi reaproveitada do projeto [grafos-bfs-bds](https://github.com/Igorsb3000/grafos-bfs-bds), com as adaptações descritas abaixo.

## Requisitos

- Python 3.10 ou superior (usa `match`/`case` e anotações como `str | None`)
- Nenhuma biblioteca externa: só a biblioteca padrão (`copy`, `random`, `unittest`)

Como pede a atividade, nenhuma biblioteca com Bellman-Ford pronto (como `networkx`) é usada.

## Estrutura

```
bellman-ford-ufrn/
├── main.py                       # Ponto de entrada do programa
├── README.md
├── estruturas/
│   ├── grafo.py                  # Classe Grafo (lista de adjacência + lista de arestas)
│   ├── construcao.py             # criar_grafo(vertices, arestas) – Questão 1
│   └── ordem_arestas.py          # Ordens alternativas das arestas – desafio
├── algoritmos/
│   ├── validacao.py              # Pré-condições: origem e extremos das arestas existentes
│   ├── bellman_ford.py           # bellman_ford(vertices, arestas, origem) – Questão 2
│   ├── ciclo_negativo.py         # Identifica os vértices do ciclo negativo detectado
│   └── caminho.py                # reconstruir_caminho(...) – Questão 4
├── dados/
│   └── exemplos.py               # Grafo-base da Figura 1
├── interface/
│   ├── entrada.py                # Leitura e validação de dados do usuário
│   ├── exibicao.py               # Rotas, resultado final, avisos e tabela de passadas
│   ├── casos_teste.py            # Os seis testes da Questão 6
│   ├── desafio.py                # Comparação de ordens e de parada antecipada
│   └── menu.py                   # Menu principal
├── utils/
│   └── formatacao.py             # Exibição de ∞, NULO e dicionários
└── tests/
    └── test_bellman_ford.py      # Testes automatizados (unittest)
```

As camadas dependem só das camadas abaixo delas: `interface` → `algoritmos` → `estruturas`/`utils`. Assim, os algoritmos podem ser usados e testados sem o menu.

## Adaptações na classe `Grafo`

Diferente do Dijkstra, que percorre os vizinhos de um vértice por vez, o Bellman-Ford percorre **todas as arestas em uma ordem fixa**, e essa ordem altera os estados intermediários. As listas de adjacência agrupam os arcos por vértice de origem e perdem a ordem global de inserção (A→B, A→C, C→B, B→D...). Por isso, a classe ganhou:

| Recurso | Motivo |
|---|---|
| Atributo `lista_arestas` | Guarda os arcos `(u, v, peso)` na ordem em que foram inseridos |
| `arestas()` | Devolve uma cópia dessa lista para o algoritmo |
| `vertices_ordenados()`, `copiar()` e `alterar_peso()` | Mesmos métodos do projeto de Dijkstra (ordem alfabética e testes sobre cópias) |

A função `bellman_ford` mantém a assinatura pedida pela atividade, `bellman_ford(vertices, arestas, origem)`, e recebe esses dados do grafo: `bellman_ford(grafo.vertices_ordenados(), grafo.arestas(), origem)`.

## Como executar

**PyCharm:** abra a pasta do projeto, clique com o botão direito em `main.py` e escolha **Run 'main'**.

**Terminal**, dentro da pasta do projeto:

```bash
python main.py
```

No Windows, o comando também pode ser `py main.py`; no macOS e Linux, `python3 main.py`.

Para rodar os testes automatizados:

```bash
python -m unittest -v
```

## Uso

Ao iniciar, escolha a origem dos dados:

1. **Grafo-base da atividade (Figura 1)**, com as arestas na ordem do enunciado.
2. **Teclado:** quantidade de vértices (nomeados de `A` até a n-ésima letra, no máximo 26), quantidade de arcos e, para cada um, origem, destino e peso.

Na leitura pelo teclado, os arcos são percorridos **na ordem digitada**. Pesos negativos e laços (como `G → G`) são aceitos; arcos repetidos, não. `A → B` e `B → A` são arcos diferentes.

Em seguida, o menu é exibido:

| Opção | Funcionalidade |
|---|---|
| 1 | Exibe a lista de adjacência e a ordem das arestas |
| 2 | Executa Bellman-Ford passo a passo: relaxamentos e estado de `distancia` e `anterior` em cada passada |
| 3 | Mostra o menor caminho entre dois vértices, com custo e número de arestas |
| 4 | Mostra os menores caminhos da origem para todos os vértices |
| 5 | Gera as tabelas da Questão 3 (distâncias e predecessores por passada) |
| 6 | Executa os seis testes da Questão 6 |
| 7 | Desafio: compara ordens das arestas, com e sem parada antecipada |
| 8 | Carrega outro grafo |
| 0 | Encerra o programa |

Observações:

- Qualquer vértice pode ser a origem (desafio). A origem da atividade é `A`.
- O predecessor só é substituído quando há **melhora estrita** (`<`).
- As atualizações valem imediatamente, então uma melhoria pode se propagar na mesma passada.
- Se uma passada não melhorar nenhuma distância, o algoritmo encerra (**parada antecipada**).
- Se houver **ciclo negativo alcançável**, o programa mostra o ciclo encontrado e não reconstrói rotas.
- Um ciclo negativo que a origem não alcança não é sinalizado.
- A opção 6 usa sempre o grafo-base, qualquer que seja o grafo carregado.

## Resultado esperado no grafo-base (origem A)

| Vértice | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| Distância | 0 | 1 | 2 | 3 | 1 | 4 |
| Anterior | – | C | A | B | D | E |

Passadas executadas: **2** (a segunda não melhora nada e encerra o algoritmo)

Rota até F: `A → C → B → D → E → F`, com custo **4**

## Testes da Questão 6

| Teste | Alteração / consulta | Resultado |
|---|---|---|
| 1 | Original; A → F | `A → C → B → D → E → F`, custo 4 |
| 2 | Original; A → A | `[A]`, custo 0 |
| 3 | Original; A → D | `A → C → B → D`, custo 3 |
| 4 | G isolado; A → G | Distância ∞, caminho vazio |
| 5 | E → B com peso −5 | Ciclo negativo alcançável `D → E → B → D` (custo −5) |
| 6 | G → G com peso −1, G isolado | Ciclo ignorado (inalcançável desde A); rota até F inalterada |

## Desafio: ordem das arestas (origem A)

| Ordem | Passadas com parada | Passadas sem parada | Distâncias finais |
|---|---|---|---|
| Original (Figura 1) | 2 | 5 | iguais |
| Invertida | 5 | 5 | iguais |
| Alfabética (origem, destino) | 3 | 5 | iguais |
| Aleatória (semente 7) | 4 | 5 | iguais |

A ordem muda os estados intermediários e o número de passadas, mas não os custos finais, quando não há ciclo negativo alcançável.

## Complexidade

| Etapa | Custo |
|---|---|
| Inicialização | O(V) |
| Até V − 1 passadas por todas as arestas | O(V · E) |
| Teste de ciclo negativo (uma passada extra) | O(E) |
| **Total** | **O(V · E)** |

Com parada antecipada, o melhor caso cai para O(E): uma passada que já define tudo, mais uma que confirma.
