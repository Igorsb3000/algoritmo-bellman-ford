"""Desafio (Parte VII) – ordens alternativas para percorrer as mesmas arestas."""
import random

Aresta = tuple[str, str, int]


def ordem_original(arestas: list[Aresta]) -> list[Aresta]:
    return list(arestas)


def ordem_invertida(arestas: list[Aresta]) -> list[Aresta]:
    return list(reversed(arestas))


def ordem_alfabetica(arestas: list[Aresta]) -> list[Aresta]:
    # Ordena pelo par (origem, destino), ignorando o peso
    return sorted(arestas, key=lambda a: (a[0], a[1]))


def ordem_aleatoria(arestas: list[Aresta], semente: int = 7) -> list[Aresta]:
    # A semente fixa torna o embaralhamento reprodutível
    embaralhadas = list(arestas)
    random.Random(semente).shuffle(embaralhadas)
    return embaralhadas


ORDENS = {
    "Original (Figura 1)": ordem_original,
    "Invertida": ordem_invertida,
    "Alfabética (origem, destino)": ordem_alfabetica,
    "Aleatória (semente 7)": ordem_aleatoria,
}
