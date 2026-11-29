def validar_entrada(vertices: list[str], arestas: list[tuple[str, str, int]],
                    origem: str) -> None:
    """Garante que a origem e os extremos de cada aresta existem."""
    if origem not in vertices:
        raise ValueError(f"O vértice de origem '{origem}' não existe no grafo.")

    conjunto = set(vertices)
    for u, v, _ in arestas:
        if u not in conjunto or v not in conjunto:
            raise ValueError(f"A aresta ({u}, {v}) usa um vértice inexistente.")
    # Diferente de Dijkstra, pesos negativos são permitidos aqui
