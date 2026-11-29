from algoritmos.bellman_ford import INFINITO


def reconstruir_caminho(anterior: dict[str, str | None], origem: str, destino: str,
                        distancia: dict[str, float]) -> list[str]:
    """
    Questão 4 – Algoritmo ReconstruirCaminho.

    Só deve ser usada quando NÃO houver ciclo negativo alcançável:
    nesse caso os predecessores podem formar um laço sem chegar à origem.
    """
    # PASSO 1 – VERIFICAR ALCANÇABILIDADE
    if distancia[destino] == INFINITO:
        return []                       # Destino inalcançável

    # PASSO 2 – RECUAR DO DESTINO ATÉ A ORIGEM
    # append() + reverse() evita inserir no início da lista a cada passo.
    # O limite de |V| passos é uma proteção extra contra laços de predecessores.
    caminho = []
    atual = destino
    for _ in range(len(anterior)):
        if atual is None:
            break
        caminho.append(atual)
        if atual == origem:
            caminho.reverse()
            return caminho              # Rota completa encontrada
        atual = anterior[atual]

    return []                           # Cadeia não chegou à origem
