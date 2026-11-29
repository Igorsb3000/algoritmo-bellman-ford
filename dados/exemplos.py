# Grafo-base da Figura 1: direcionado, com pesos negativos e sem ciclos negativos.
# A ORDEM das arestas é a do enunciado e influencia os estados intermediários.
VERTICES_BASE = ["A", "B", "C", "D", "E", "F"]
ARESTAS_BASE = [
    ("A", "B", 4), ("A", "C", 2), ("C", "B", -1),
    ("B", "D", 2), ("C", "D", 5), ("D", "E", -2),
    ("E", "F", 3), ("B", "F", 10), ("C", "E", 7),
]
ORIGEM_BASE = "A"
DESTINO_BASE = "F"
