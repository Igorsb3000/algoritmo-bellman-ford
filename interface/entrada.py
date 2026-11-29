"""Leitura e validação dos dados digitados (adaptado de utils/entrada.py do grafos-bfs-bds)."""


def ler_inteiro(mensagem: str) -> int:
    while True:
        valor = input(mensagem).strip()
        try:
            return int(valor)
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")


def ler_letra(mensagem: str) -> str:
    while True:
        valor = input(mensagem).strip()
        if len(valor) == 1 and valor.isalpha():
            # Padroniza em maiúscula: "a" e "A" são o mesmo vértice
            return valor.upper()
        print("Valor inválido. Digite uma única letra.")


def ler_opcao(mensagem: str, opcoes: range | list[int]) -> int:
    opcao = ler_inteiro(mensagem)
    while opcao not in opcoes:
        opcao = ler_inteiro(f"Opção inválida. Escolha entre {', '.join(map(str, opcoes))}: ")
    return opcao


def ler_vertice(vertices: set[str] | list[str], mensagem: str) -> str:
    """Lê uma letra e só aceita se ela for um vértice do grafo."""
    vertice = ler_letra(mensagem)
    while vertice not in vertices:
        opcoes = ", ".join(sorted(vertices))
        vertice = ler_letra(f"Informe um destes vértices ({opcoes}): ")
    return vertice


def ler_grafo_direcionado() -> tuple[list[str], list[tuple[str, str, int]]]:
    """
    Retorna os vértices (A até a n-ésima letra) e os arcos (u, v, peso),
    na ordem em que foram digitados: essa ordem é a usada nas passadas.
    """
    n = ler_inteiro("Quantidade de vértices: ")
    while not (1 <= n <= 26):
        n = ler_inteiro("Informe entre 1 e 26 vértices: ")
    vertices = [chr(ord("A") + i) for i in range(n)]
    print(f"Vértices: {', '.join(vertices)}")

    # Direcionado com laços: cada um dos n vértices pode ter arco para os n vértices
    max_arcos = n * n
    m = ler_inteiro("Quantidade de arcos: ")
    while not (0 <= m <= max_arcos):
        m = ler_inteiro(f"Informe entre 0 e {max_arcos} arcos: ")

    print("Os arcos serão percorridos na ordem digitada. Pesos negativos são aceitos.")
    arestas: list[tuple[str, str, int]] = []
    while len(arestas) < m:
        print(f"\nArco {len(arestas) + 1} de {m} (origem → destino):")
        u = ler_letra("  Origem: ")
        v = ler_letra("  Destino: ")

        if u not in vertices or v not in vertices:
            print(f"  Os vértices devem estar entre A e {vertices[-1]}.")
        # Direcionado: A → B e B → A são arcos diferentes; só (u, v) repetido é recusado
        elif any((a, b) == (u, v) for a, b, _ in arestas):
            print(f"  O arco {u} → {v} já foi inserido.")
        else:
            # Laços são aceitos: um laço negativo (ex.: G → G) é um ciclo negativo
            arestas.append((u, v, ler_inteiro("  Peso: ")))

    return vertices, arestas
