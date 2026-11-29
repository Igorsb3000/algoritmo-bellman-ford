"""Questão 6 – execução dos seis testes de validação sobre o grafo-base."""
from collections.abc import Callable

from algoritmos.bellman_ford import Passada, bellman_ford
from dados.exemplos import ARESTAS_BASE, VERTICES_BASE
from estruturas.construcao import criar_grafo
from estruturas.grafo import Grafo
from interface.exibicao import avisar_ciclo, descrever_rota
from utils.formatacao import formatar_dicionario


def _sem_alteracao(grafo: Grafo) -> None:
    pass


def _adicionar_isolado(grafo: Grafo) -> None:
    grafo.adicionar_vertice("G")


def _adicionar_ciclo_alcancavel(grafo: Grafo) -> None:
    # Fecha o ciclo B → D → E → B, de custo 2 + (−2) + (−5) = −5
    grafo.adicionar(("E", "B", -5))


def _adicionar_ciclo_inalcancavel(grafo: Grafo) -> None:
    # Laço negativo em G, mas nenhuma aresta leva de A até G
    grafo.adicionar(("G", "G", -1))


# (descrição, alteração aplicada na cópia, origem, destino, o que verificar)
CASOS: list[tuple[str, Callable[[Grafo], None], str, str, str]] = [
    ("Original", _sem_alteracao, "A", "F", "Custo mínimo e rota"),
    ("Original", _sem_alteracao, "A", "A", "Custo zero; rota [A]"),
    ("Original", _sem_alteracao, "A", "D", "Predecessores e custo"),
    ("Adicionar G isolado", _adicionar_isolado, "A", "G", "Infinito e caminho vazio"),
    ("Adicionar E → B com peso −5", _adicionar_ciclo_alcancavel, "A", "F",
     "Detecção de ciclo negativo alcançável"),
    ("Adicionar G → G com peso −1, G isolado", _adicionar_ciclo_inalcancavel, "A", "F",
     "Não sinalizar ciclo inalcançável desde A"),
]


def executar_casos_teste() -> None:
    original = criar_grafo(VERTICES_BASE, ARESTAS_BASE)

    for numero, (descricao, alterar, origem, destino, verificar) in enumerate(CASOS, start=1):
        # Cada teste parte de uma cópia: o grafo-base fica intacto
        grafo = original.copiar()
        alterar(grafo)
        vertices, arestas = grafo.vertices_ordenados(), grafo.arestas()

        historico: list[Passada] = []
        distancia, anterior, ciclo = bellman_ford(vertices, arestas, origem, historico=historico)

        print(f"\n{'=' * 60}\nTeste {numero} – {descricao}; {origem} → {destino}")
        print(f"Verificar: {verificar}")
        for i, dist, ant, mudou in historico:
            print(f"  Passada {i} ({'melhorou' if mudou else 'sem melhora'}):")
            print(f"    distancia = {formatar_dicionario(dist)}")
            print(f"    anterior  = {formatar_dicionario(ant)}")

        if ciclo:
            avisar_ciclo(vertices, arestas, distancia, anterior)
        else:
            print("Ciclo negativo alcançável: não")
            print(descrever_rota(anterior, origem, destino, distancia))
