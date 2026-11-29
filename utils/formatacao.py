def formatar(valor: float | str | None) -> str:
    """Mostra infinito como ∞ e NULO (None) como –."""
    if valor is None:
        return "–"
    if valor == float("inf"):
        return "∞"
    return str(valor)


def formatar_dicionario(dados: dict) -> str:
    return "{" + ", ".join(f"{k}: {formatar(v)}" for k, v in dados.items()) + "}"


def formatar_arestas(arestas: list[tuple[str, str, int]]) -> str:
    return ", ".join(f"{u}→{v}({peso})" for u, v, peso in arestas)
