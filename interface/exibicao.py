from algoritmos.bellman_ford import Aresta, Passada
from algoritmos.caminho import reconstruir_caminho
from algoritmos.ciclo_negativo import encontrar_ciclo_negativo
from utils.formatacao import formatar


def exibir_resultado_final(distancia: dict[str, float], anterior: dict[str, str | None]) -> None:
    print("\nResultado final:")
    print(f"  {'Vértice':<8}{'Distância':<11}Anterior")
    for v in distancia:
        print(f"  {v:<8}{formatar(distancia[v]):<11}{formatar(anterior[v])}")


def descrever_rota(anterior: dict[str, str | None], origem: str, destino: str,
                   distancia: dict[str, float]) -> str:
    caminho = reconstruir_caminho(anterior, origem, destino, distancia)
    if not caminho:
        return f"{origem} → {destino}: não existe caminho (distância ∞)"
    arestas = len(caminho) - 1
    return (f"{origem} → {destino}: {' → '.join(caminho)} | custo {distancia[destino]} "
            f"| {arestas} aresta{'s' if arestas != 1 else ''}")


def avisar_ciclo(vertices: list[str], arestas: list[Aresta],
                 distancia: dict[str, float], anterior: dict[str, str | None]) -> None:
    ciclo = encontrar_ciclo_negativo(vertices, arestas, distancia, anterior)
    custo = sum(next(p for a, b, p in arestas if (a, b) == (u, v))
                for u, v in zip(ciclo, ciclo[1:]))
    print("\nATENÇÃO: existe ciclo negativo alcançável a partir da origem.")
    print(f"Ciclo encontrado: {' → '.join(ciclo)} (custo {custo})")
    print("As distâncias dos vértices afetados não têm mínimo finito,")
    print("por isso nenhuma rota é reconstruída.")


def exibir_tabela_passadas(vertices: list[str], origem: str,
                           historico: list[Passada]) -> None:
    """Questão 3 – tabelas de distâncias e de predecessores por passada."""
    largura = 6
    cabecalho = f"{'Etapa':<12}" + "".join(f"{f'd({v})':<{largura}}" for v in vertices) + "Melhorou?"
    print("\nTabela de distâncias")
    print(cabecalho)
    print("-" * len(cabecalho))

    inicial = "".join(f"{('0' if v == origem else '∞'):<{largura}}" for v in vertices)
    print(f"{'Inicial':<12}{inicial}")
    for i, distancia, _, mudou in historico:
        valores = "".join(f"{formatar(distancia[v]):<{largura}}" for v in vertices)
        print(f"{f'Passada {i}':<12}{valores}{'sim' if mudou else 'não'}")

    # A origem não tem predecessor, por isso fica fora desta tabela
    outros = [v for v in vertices if v != origem]
    largura_ant = 8
    cabecalho = f"{'Momento':<17}" + "".join(f"{f'ant({v})':<{largura_ant}}" for v in outros)
    print("\nTabela de predecessores")
    print(cabecalho)
    print("-" * len(cabecalho))
    print(f"{'Inicial':<17}" + "".join(f"{'–':<{largura_ant}}" for _ in outros))
    for i, _, anterior, _ in historico:
        valores = "".join(f"{formatar(anterior[v]):<{largura_ant}}" for v in outros)
        print(f"{f'Após {i}ª passada':<17}{valores}")
