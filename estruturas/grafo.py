import copy


class Grafo:
    """
    Grafo representado por lista de adjacência com dicionário.

    Classe reaproveitada do projeto grafos-bfs-bds (digrafos_ponderados/grafo.py),
    já usada no projeto de Dijkstra. Cada entrada de adj[u] é apenas o vizinho v
    (grafo sem pesos) ou o par (v, peso) quando as arestas são ponderadas.

    Adaptações feitas para o estudo dirigido de Bellman-Ford:
      - lista_arestas: o algoritmo percorre TODAS as arestas na ordem de
        inserção (A→B, A→C, C→B, B→D...). As listas de adjacência agrupam
        os arcos por vértice de origem e perdem essa ordem global, por isso
        a sequência de inserção passa a ser guardada à parte;
      - arestas(): devolve essa sequência para o algoritmo;
      - vertices_ordenados(), copiar() e alterar_peso(), como no projeto de Dijkstra.
    """

    # PASSO 1 – CRIAÇÃO DA ESTRUTURA DO GRAFO
    def __init__(self, direcionado: bool = False, ponderado: bool = False):
        self.vertices: set[str] = set()                    # Todos os vértices existentes
        self.adj: dict[str, list] = {}                     # Vizinhos de cada vértice
        self.lista_arestas: list[tuple[str, str, int]] = []  # Arcos na ordem de inserção
        self.direcionado = direcionado
        self.ponderado = ponderado

    # PASSO 2 – CADASTRO DE UM VÉRTICE
    def adicionar_vertice(self, v: str) -> None:
        # Impede que um mesmo vértice seja cadastrado mais de uma vez
        if v not in self.vertices:
            self.vertices.add(v)
            self.adj[v] = []

    def adicionar_aresta_dirigida(self, u: str, v: str) -> None:
        self.adicionar_vertice(u)
        self.adicionar_vertice(v)
        self.adj[u].append(v)

    def adicionar_aresta_ponderada(self, u: str, v: str, peso: int) -> None:
        self.adicionar_vertice(u)
        self.adicionar_vertice(v)
        self.adj[u].append((v, peso))
        self.adj[v].append((u, peso))
        # Sem direção, a aresta equivale a dois arcos: u → v e v → u
        self.lista_arestas += [(u, v, peso), (v, u, peso)]

    def adicionar_arco_ponderado(self, u: str, v: str, peso: int) -> None:
        self.adicionar_vertice(u)
        self.adicionar_vertice(v)
        # Apenas u → v: o sentido da seta é respeitado, sem ligação de retorno
        self.adj[u].append((v, peso))
        self.lista_arestas.append((u, v, peso))

    def adicionar(self, aresta: tuple) -> None:
        """Escolhe a inserção certa conforme o tipo do grafo."""
        if self.direcionado and self.ponderado:
            self.adicionar_arco_ponderado(*aresta)
        elif self.direcionado:
            self.adicionar_aresta_dirigida(*aresta)
        elif self.ponderado:
            self.adicionar_aresta_ponderada(*aresta)
        else:
            u, v = aresta
            self.adicionar_vertice(u)
            self.adicionar_vertice(v)
            self.adj[u].append(v)
            self.adj[v].append(u)

    def vizinhos(self, u: str) -> list:
        """Pares (vizinho, peso) ordenados pela letra do vizinho."""
        return sorted(self.adj[u])

    def vertices_ordenados(self) -> list[str]:
        return sorted(self.vertices)

    def arestas(self) -> list[tuple[str, str, int]]:
        # Cópia: quem reordena a lista (desafio) não altera o grafo
        return list(self.lista_arestas)

    def alterar_peso(self, u: str, v: str, novo_peso: int) -> None:
        """Troca o peso do arco u → v (e de v → u, se não direcionado)."""
        if not self.ponderado:
            raise ValueError("Só é possível alterar pesos em grafos ponderados.")

        sentidos = [(u, v)] if self.direcionado else [(u, v), (v, u)]
        for origem, destino in sentidos:
            entradas = self.adj.get(origem, [])
            posicao = next((i for i, (w, _) in enumerate(entradas) if w == destino), None)
            if posicao is None:
                raise ValueError(f"A aresta ({u}, {v}) não existe no grafo.")
            entradas[posicao] = (destino, novo_peso)

            # Mantém a lista de arestas coerente com a lista de adjacência
            indice = next(i for i, (a, b, _) in enumerate(self.lista_arestas)
                          if (a, b) == (origem, destino))
            self.lista_arestas[indice] = (origem, destino, novo_peso)

    def copiar(self) -> "Grafo":
        # Cópia profunda: alterar a cópia não pode afetar o grafo original
        return copy.deepcopy(self)

    # PASSO 3 – CONFERÊNCIA DA REPRESENTAÇÃO
    def exibir_lista_adjacencia(self) -> None:
        for u in self.vertices_ordenados():
            if self.ponderado:
                entradas = ", ".join(f"({v}, {p})" for v, p in self.vizinhos(u))
            else:
                entradas = ", ".join(self.vizinhos(u))
            print(f"{u} → [{entradas}]")
