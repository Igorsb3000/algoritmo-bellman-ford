from algoritmos.validacao import validar_entrada
from utils.formatacao import formatar, formatar_dicionario

INFINITO = float("inf")

Aresta = tuple[str, str, int]
# Registro de uma passada: (número, cópia de distancia, cópia de anterior, houve melhora)
Passada = tuple[int, dict[str, float], dict[str, str | None], bool]


def bellman_ford(vertices: list[str], arestas: list[Aresta], origem: str,
                 exibir: bool = False, historico: list[Passada] | None = None,
                 parada_antecipada: bool = True
                 ) -> tuple[dict[str, float], dict[str, str | None], bool]:
    """
    Questão 2 – Algoritmo BellmanFord(V, arestas, origem).

    Retorna (distancia, anterior, ciclo_negativo).

    exibir:            imprime os relaxamentos e o estado ao fim de cada passada.
    historico:         se informado, recebe um registro por passada (Questão 3).
    parada_antecipada: encerra quando uma passada não melhora nada; False força
                       as |V|−1 passadas, para a comparação do desafio.
    """
    validar_entrada(vertices, arestas, origem)

    # PASSO 1 – INICIALIZAR DISTÂNCIAS E PREDECESSORES
    distancia: dict[str, float] = {}
    anterior: dict[str, str | None] = {}
    for v in sorted(vertices):
        distancia[v] = INFINITO     # Ainda não há rota conhecida
        anterior[v] = None          # Nenhum predecessor registrado
    distancia[origem] = 0           # Custo da origem para ela mesma

    # PASSO 2 – REPETIR ATÉ |V|−1 PASSADAS
    # Um caminho mínimo sem ciclos tem no máximo |V|−1 arestas. Cada passada
    # garante pelo menos mais uma aresta correta desse caminho, então |V|−1
    # passadas bastam quando não há ciclo negativo.
    for i in range(1, len(vertices)):
        mudou = False               # Detecta se houve melhoria nesta passada
        if exibir:
            print(f"\nPassada {i}:")

        for u, v, peso in arestas:
            # Partir de um vértice inalcançável daria ∞ + peso: sem sentido
            if distancia[u] == INFINITO:
                continue
            candidato = distancia[u] + peso

            # Relaxamento da aresta u → v, somente com melhora ESTRITA.
            # A atualização vale imediatamente, então uma melhoria pode se
            # propagar ainda na mesma passada (ex.: C→B logo após A→C).
            if candidato < distancia[v]:
                if exibir:
                    print(f"  Relaxa {u}→{v}: {formatar(distancia[v])} → {candidato} "
                          f"({distancia[u]} {'+' if peso >= 0 else '−'} {abs(peso)})")
                distancia[v] = candidato
                anterior[v] = u     # Salvar predecessor
                mudou = True

        # Registrar estado da passada
        if exibir:
            if not mudou:
                print("  Nenhuma distância melhorou.")
            print(f"  distancia = {formatar_dicionario(distancia)}")
            print(f"  anterior  = {formatar_dicionario(anterior)}")
        if historico is not None:
            historico.append((i, dict(distancia), dict(anterior), mudou))

        # Parada antecipada: se nada mudou, as próximas passadas repetiriam
        # exatamente os mesmos cálculos e também não mudariam nada
        if not mudou and parada_antecipada:
            if exibir:
                print("  Parada antecipada: as distâncias já estão definitivas.")
            break

    # PASSO 3 – TESTAR CICLO NEGATIVO ALCANÇÁVEL
    # Após |V|−1 passadas, sem ciclo negativo nada mais pode melhorar.
    # Se alguma aresta ainda relaxa, existe um ciclo negativo alcançável.
    # A condição distancia[u] ≠ ∞ ignora ciclos que a origem não alcança.
    for u, v, peso in arestas:
        if distancia[u] != INFINITO and distancia[u] + peso < distancia[v]:
            if exibir:
                print(f"\nCiclo negativo alcançável: {u}→{v} ainda melhora "
                      f"{formatar(distancia[v])} para {distancia[u] + peso}.")
            return distancia, anterior, True

    # PASSO 4 – DEVOLVER RESULTADOS
    return distancia, anterior, False
