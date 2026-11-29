"""Desafio (Parte VII) – ordem das arestas e parada antecipada."""
from algoritmos.bellman_ford import Passada, bellman_ford
from estruturas.grafo import Grafo
from estruturas.ordem_arestas import ORDENS
from interface.exibicao import exibir_tabela_passadas
from utils.formatacao import formatar_arestas, formatar_dicionario


def comparar_ordens(grafo: Grafo, origem: str) -> None:
    vertices = grafo.vertices_ordenados()
    referencia = None

    print(f"\n{'Ordem':<30}{'Com parada':>12}{'Sem parada':>12}  Mesmas distâncias finais?")
    for nome, ordenar in ORDENS.items():
        arestas = ordenar(grafo.arestas())

        historico_com: list[Passada] = []
        distancia, _, ciclo = bellman_ford(vertices, arestas, origem, historico=historico_com)
        historico_sem: list[Passada] = []
        bellman_ford(vertices, arestas, origem, historico=historico_sem,
                     parada_antecipada=False)

        # A primeira ordem (a original) serve de referência para as demais
        if referencia is None:
            referencia = distancia
        iguais = "sim" if distancia == referencia else "NÃO"
        if ciclo:
            iguais = "– (ciclo negativo)"
        print(f"{nome:<30}{len(historico_com):>12}{len(historico_sem):>12}  {iguais}")

    print("\nA contagem com parada inclui a última passada, que apenas confirma")
    print("que nada mudou. Sem parada, são sempre |V|−1 passadas.")


def detalhar_ordem(grafo: Grafo, origem: str, numero_ordem: int) -> None:
    nome, ordenar = list(ORDENS.items())[numero_ordem - 1]
    arestas = ordenar(grafo.arestas())
    vertices = grafo.vertices_ordenados()

    historico: list[Passada] = []
    distancia, anterior, ciclo = bellman_ford(vertices, arestas, origem, historico=historico)

    print(f"\nOrdem: {nome}")
    print(f"Arestas: {formatar_arestas(arestas)}")
    exibir_tabela_passadas(vertices, origem, historico)
    if not ciclo:
        print(f"\nDistâncias finais: {formatar_dicionario(distancia)}")
