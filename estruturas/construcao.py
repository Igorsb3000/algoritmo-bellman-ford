from estruturas.grafo import Grafo


def criar_grafo(vertices: list[str], arestas: list[tuple[str, str, int]]) -> Grafo:
    """
    Questão 1 – Algoritmo CriarGrafoDirecionadoPonderado.

    Devolve um Grafo cujo atributo `adj` é a lista de adjacência pedida
    na atividade: dicionário {vértice: [(destino, peso), ...]}.
    """
    grafo = Grafo(direcionado=True, ponderado=True)

    # PASSO 1 – INICIALIZAR AS LISTAS
    # Todos os vértices devem existir, inclusive os isolados (ex.: G nos testes 4 e 6)
    for v in vertices:
        grafo.adicionar_vertice(v)

    # PASSO 2 – REGISTRAR ARCOS COM PESOS
    # Apenas (v, peso) em lista[u]: a seta u → v não autoriza o caminho de volta
    for u, v, peso in arestas:
        grafo.adicionar((u, v, peso))

    return grafo
