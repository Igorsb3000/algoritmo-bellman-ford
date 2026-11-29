from algoritmos.bellman_ford import Passada, bellman_ford
from dados.exemplos import ARESTAS_BASE, DESTINO_BASE, ORIGEM_BASE, VERTICES_BASE
from estruturas.construcao import criar_grafo
from estruturas.grafo import Grafo
from estruturas.ordem_arestas import ORDENS
from interface.casos_teste import executar_casos_teste
from interface.desafio import comparar_ordens, detalhar_ordem
from interface.entrada import ler_grafo_direcionado, ler_opcao, ler_vertice
from interface.exibicao import (avisar_ciclo, descrever_rota, exibir_resultado_final,
                                exibir_tabela_passadas)
from utils.formatacao import formatar_arestas

MENU_PRINCIPAL = """
=================================================
BELLMAN-FORD – Grafo direcionado e ponderado
=================================================
1 - Exibir lista de adjacência e ordem das arestas
2 - Executar Bellman-Ford passo a passo
3 - Menor caminho entre dois vértices
4 - Menores caminhos da origem para todos
5 - Tabela de passadas (Questão 3)
6 - Testes de validação (Questão 6)
7 - Desafio: ordem das arestas e parada antecipada
8 - Carregar outro grafo
0 - Sair
================================================="""


def carregar_grafo() -> Grafo:
    print("\nOrigem dos dados:")
    print("1 - Usar o grafo-base da atividade (Figura 1)")
    print("2 - Informar o grafo pelo teclado")
    if ler_opcao("Escolha: ", [1, 2]) == 1:
        vertices, arestas = VERTICES_BASE, ARESTAS_BASE
    else:
        vertices, arestas = ler_grafo_direcionado()

    grafo = criar_grafo(vertices, arestas)
    print("\nGrafo carregado:")
    exibir_grafo(grafo)
    return grafo


def exibir_grafo(grafo: Grafo) -> None:
    grafo.exibir_lista_adjacencia()
    print(f"\nOrdem das arestas: {formatar_arestas(grafo.arestas())}")


def ler_origem(grafo: Grafo) -> str:
    # Desafio: qualquer vértice pode ser a origem; A é a origem da atividade
    return ler_vertice(grafo.vertices, f"Vértice de origem (ex.: {ORIGEM_BASE}): ")


def executar(grafo: Grafo, origem: str, exibir: bool = False,
             historico: list[Passada] | None = None):
    return bellman_ford(grafo.vertices_ordenados(), grafo.arestas(), origem,
                        exibir=exibir, historico=historico)


def executar_passo_a_passo(grafo: Grafo) -> None:
    origem = ler_origem(grafo)
    distancia, anterior, ciclo = executar(grafo, origem, exibir=True)
    exibir_resultado_final(distancia, anterior)
    if ciclo:
        avisar_ciclo(grafo.vertices_ordenados(), grafo.arestas(), distancia, anterior)


def mostrar_caminhos(grafo: Grafo, todos: bool) -> None:
    origem = ler_origem(grafo)
    destinos = (grafo.vertices_ordenados() if todos else
                [ler_vertice(grafo.vertices, f"Vértice de destino (ex.: {DESTINO_BASE}): ")])

    distancia, anterior, ciclo = executar(grafo, origem)
    # A atividade pede para só reconstruir rotas sem ciclo negativo alcançável
    if ciclo:
        avisar_ciclo(grafo.vertices_ordenados(), grafo.arestas(), distancia, anterior)
        return

    if todos:
        exibir_resultado_final(distancia, anterior)
        print()
    for destino in destinos:
        print(descrever_rota(anterior, origem, destino, distancia))


def mostrar_tabela(grafo: Grafo) -> None:
    origem = ler_origem(grafo)
    historico: list[Passada] = []
    distancia, anterior, ciclo = executar(grafo, origem, historico=historico)
    exibir_tabela_passadas(grafo.vertices_ordenados(), origem, historico)
    if ciclo:
        avisar_ciclo(grafo.vertices_ordenados(), grafo.arestas(), distancia, anterior)


def menu_desafio(grafo: Grafo) -> None:
    origem = ler_origem(grafo)
    comparar_ordens(grafo, origem)

    print("\nVer a tabela de passadas de uma ordem:")
    for numero, nome in enumerate(ORDENS, start=1):
        print(f"{numero} - {nome}")
    print("0 - Voltar")
    escolha = ler_opcao("Escolha: ", range(len(ORDENS) + 1))
    if escolha:
        detalhar_ordem(grafo, origem, escolha)


def iniciar() -> None:
    grafo = carregar_grafo()

    while True:
        print(MENU_PRINCIPAL)
        match ler_opcao("Escolha uma opção: ", range(9)):
            case 1:
                exibir_grafo(grafo)
            case 2:
                executar_passo_a_passo(grafo)
            case 3:
                mostrar_caminhos(grafo, todos=False)
            case 4:
                mostrar_caminhos(grafo, todos=True)
            case 5:
                mostrar_tabela(grafo)
            case 6:
                # Os testes usam sempre o grafo-base, qualquer que seja o grafo carregado
                executar_casos_teste()
            case 7:
                menu_desafio(grafo)
            case 8:
                grafo = carregar_grafo()
            case 0:
                print("Encerrando...")
                break
