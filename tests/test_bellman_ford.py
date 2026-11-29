import unittest

from algoritmos.bellman_ford import INFINITO, Passada, bellman_ford
from algoritmos.caminho import reconstruir_caminho
from algoritmos.ciclo_negativo import encontrar_ciclo_negativo
from dados.exemplos import ARESTAS_BASE, VERTICES_BASE
from estruturas.construcao import criar_grafo
from estruturas.ordem_arestas import ORDENS


def executar(grafo, origem="A", **opcoes):
    return bellman_ford(grafo.vertices_ordenados(), grafo.arestas(), origem, **opcoes)


class TestCriarGrafo(unittest.TestCase):
    def test_arcos_apenas_no_sentido_indicado(self):
        grafo = criar_grafo(VERTICES_BASE, ARESTAS_BASE)
        self.assertEqual(grafo.vizinhos("C"), [("B", -1), ("D", 5), ("E", 7)])
        self.assertNotIn(("C", -1), grafo.vizinhos("B"))
        self.assertEqual(grafo.vizinhos("F"), [])

    def test_ordem_de_insercao_preservada(self):
        grafo = criar_grafo(VERTICES_BASE, ARESTAS_BASE)
        self.assertEqual(grafo.arestas(), ARESTAS_BASE)

    def test_copia_nao_altera_original(self):
        original = criar_grafo(VERTICES_BASE, ARESTAS_BASE)
        copia = original.copiar()
        copia.adicionar(("E", "B", -5))
        self.assertEqual(len(original.arestas()), 9)
        self.assertEqual(len(copia.arestas()), 10)


class TestBellmanFord(unittest.TestCase):
    def setUp(self):
        self.grafo = criar_grafo(VERTICES_BASE, ARESTAS_BASE)

    def test_distancias_e_predecessores_do_exemplo(self):
        distancia, anterior, ciclo = executar(self.grafo)
        self.assertFalse(ciclo)
        self.assertEqual(distancia, {"A": 0, "B": 1, "C": 2, "D": 3, "E": 1, "F": 4})
        self.assertEqual(anterior, {"A": None, "B": "C", "C": "A", "D": "B", "E": "D", "F": "E"})

    def test_parada_antecipada_na_segunda_passada(self):
        historico: list[Passada] = []
        executar(self.grafo, historico=historico)
        self.assertEqual([mudou for *_, mudou in historico], [True, False])

    def test_sem_parada_executa_v_menos_1_passadas(self):
        historico: list[Passada] = []
        executar(self.grafo, historico=historico, parada_antecipada=False)
        self.assertEqual(len(historico), len(VERTICES_BASE) - 1)

    def test_rotas(self):
        distancia, anterior, _ = executar(self.grafo)
        esperadas = {"F": ["A", "C", "B", "D", "E", "F"], "A": ["A"],
                     "B": ["A", "C", "B"], "D": ["A", "C", "B", "D"]}
        for destino, rota in esperadas.items():
            self.assertEqual(reconstruir_caminho(anterior, "A", destino, distancia), rota)

    def test_vertice_isolado(self):
        grafo = self.grafo.copiar()
        grafo.adicionar_vertice("G")
        distancia, anterior, ciclo = executar(grafo)
        self.assertFalse(ciclo)
        self.assertEqual(distancia["G"], INFINITO)
        self.assertEqual(reconstruir_caminho(anterior, "A", "G", distancia), [])

    def test_ciclo_negativo_alcancavel(self):
        grafo = self.grafo.copiar()
        grafo.adicionar(("E", "B", -5))
        distancia, anterior, ciclo = executar(grafo)
        self.assertTrue(ciclo)
        encontrado = encontrar_ciclo_negativo(grafo.vertices_ordenados(), grafo.arestas(),
                                              distancia, anterior)
        self.assertEqual(set(encontrado), {"B", "D", "E"})
        self.assertEqual(encontrado[0], encontrado[-1])

    def test_ciclo_negativo_inalcancavel_nao_e_sinalizado(self):
        grafo = self.grafo.copiar()
        grafo.adicionar(("G", "G", -1))
        _, _, ciclo = executar(grafo)
        self.assertFalse(ciclo)

    def test_ordem_das_arestas_nao_muda_o_resultado_final(self):
        esperado, _, _ = executar(self.grafo)
        for ordenar in ORDENS.values():
            distancia, _, ciclo = bellman_ford(VERTICES_BASE, ordenar(ARESTAS_BASE), "A")
            self.assertFalse(ciclo)
            self.assertEqual(distancia, esperado)

    def test_origem_inexistente(self):
        with self.assertRaises(ValueError):
            executar(self.grafo, origem="Z")


if __name__ == "__main__":
    unittest.main()
