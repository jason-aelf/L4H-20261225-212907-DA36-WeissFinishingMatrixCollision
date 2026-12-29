"""Exact geometric-sign certificates for sibling components without a global reset clock."""

from collections import Counter
from itertools import combinations

from check_da36_cycle_components import cycle_density_terms
from check_da36_five_six_components import completion_terms, representatives
from check_da36_small_components import marked_density_terms


def geometric_sign(terms):
    nonzero = {r: c for r, c in terms.items() if c}
    if not nonzero:
        return
    minimum = min(nonzero)
    if minimum >= 1:
        return
    sign = 1 if nonzero[minimum] > 0 else -1
    dominant = sign * nonzero.pop(minimum)
    ratios = [(1 - r) / (1 - minimum) for r in nonzero]
    coefficients = [sign * c for c in nonzero.values()]
    for prefix in range(129):
        if dominant > -sum(coefficient for coefficient in coefficients if coefficient < 0):
            return sign, prefix
        if dominant + sum(coefficients) <= 0:
            return
        coefficients = [coefficient * ratio for coefficient, ratio in zip(coefficients, ratios)]


def exclude_discrete(graph):
    order = len(graph)
    vertices = range(order)
    terms = completion_terms(graph)
    for x, y in combinations(vertices, 2):
        certificate = geometric_sign({r: row[x] - row[y] for r, row in terms.items()})
        if certificate:
            return "completion", certificate[1]
    for terminal in vertices:
        candidates = [x for x in vertices if x != terminal]
        for x, y in combinations(candidates, 2):
            certificate = geometric_sign({r: c / r for r, c in marked_density_terms(graph, terminal, x, y).items()})
            if certificate:
                return "marked tail", certificate[1]
    return "unresolved", 0


if __name__ == "__main__":
    expected = [(1, 0, 1, 2, 0), (4, 1, 1, 3, 1), (19, 1, 1, 9, 2),
                (107, 4, 1, 17, 5), (850, 2, 1, 54, 6)]
    for order, result in enumerate(expected, start=3):
        counts = Counter()
        bounds = Counter()
        for graph in representatives(order):
            if all(len(adjacent) == order - 1 for adjacent in graph):
                counts["clique"] += 1
                continue
            method, bound = exclude_discrete(graph)
            counts[method] += 1
            bounds[method] = max(bounds[method], bound)
            if method == "unresolved":
                print(f"Order {order} unresolved: {graph}.", flush=True)
        assert counts["unresolved"] == 0
        assert result == (counts["completion"], counts["marked tail"], counts["clique"],
                          bounds["completion"], bounds["marked tail"])
        print(f"Order {order}: {dict(counts)}; maximum finite prefixes {dict(bounds)}.", flush=True)
    for size, prefix in enumerate((1, 2, 3, 4, 5, 6, 7, 9, 10, 12, 13, 15, 16), start=4):
        result = geometric_sign({r: c / r for r, c in cycle_density_terms(size).items()})
        assert result == (1, prefix)
        print(f"C{size}: {result}.", flush=True)
