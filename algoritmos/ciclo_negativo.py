from algoritmos.bellman_ford import INFINITO, Aresta


def encontrar_ciclo_negativo(vertices: list[str], arestas: list[Aresta],
                             distancia: dict[str, float],
                             anterior: dict[str, str | None]) -> list[str]:
    """
    Recurso extra: devolve os vértices de um ciclo negativo alcançável,
    em ordem, para mostrar ao usuário qual ciclo foi detectado.
    Retorna lista vazia se nenhuma aresta ainda puder ser relaxada.
    """
    anterior = dict(anterior)   # Não altera o resultado original

    for u, v, peso in arestas:
        if distancia[u] != INFINITO and distancia[u] + peso < distancia[v]:
            anterior[v] = u

            # v pode estar FORA do ciclo, apenas alcançado por ele. Recuar |V|
            # vezes pelos predecessores garante cair dentro do ciclo, pois
            # qualquer cadeia mais longa que |V| repete algum vértice.
            atual = v
            for _ in range(len(vertices)):
                atual = anterior[atual]

            # Percorre o ciclo a partir de um vértice dele até voltar ao início
            ciclo = [atual]
            vertice = anterior[atual]
            while vertice != atual:
                ciclo.append(vertice)
                vertice = anterior[vertice]
            ciclo.append(atual)
            ciclo.reverse()     # Predecessores apontam para trás: inverte o sentido
            return ciclo

    return []
