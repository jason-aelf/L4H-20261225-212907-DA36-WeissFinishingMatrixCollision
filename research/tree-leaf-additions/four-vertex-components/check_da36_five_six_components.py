"""Search exact completion and marked-tail signs over small graph isomorphism classes."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations

from check_da36_boundary import harmonic, laplacian, reached
from check_da36_cycle_components import rounded_lower_polynomial
from check_da36_small_components import marked_density_terms, positive_transformed_coefficients
from check_da36_tree_collision import add_edges, edge_subsets


def representatives(order):
    pairs = tuple(combinations(range(order), 2))
    bit = {edge: 1 << i for i, edge in enumerate(pairs)}
    maps = [
        [bit[tuple(sorted((image[x], image[y])))] for x, y in pairs]
        for image in permutations(range(order))
    ]
    seen = set()
    for mask in range(1 << len(pairs)):
        if mask in seen:
            continue
        indices = [i for i in range(len(pairs)) if mask >> i & 1]
        graph = add_edges([set() for _ in range(order)], [pairs[i] for i in indices])
        seen.update(sum(image[i] for i in indices) for image in maps)
        if len(reached(graph)) == order:
            yield graph


def completion_terms(graph):
    order = len(graph)
    kill = order
    lap = laplacian(add_edges(graph + [set()], [(x, kill) for x in range(order)]))
    terms = defaultdict(lambda: [Q(0)] * order)
    for targets in edge_subsets(tuple(range(order))):
        h = harmonic(lap, [kill, *targets])
        rate = 1 - sum(h[x][0] for x in range(order)) / order
        for x in range(order):
            terms[rate][x] += (-1)**len(targets) * h[x][0]
    return terms


def certify(terms):
    nonzero = {r: c for r, c in terms.items() if c}
    if not nonzero:
        return
    sign = 1 if nonzero[min(nonzero)] > 0 else -1
    if sign * sum(nonzero.values()) <= 0:
        return
    oriented = {r: sign * c for r, c in nonzero.items()}
    for mesh in (25, 50, 100, 200, 400, 800, 1600, 3200):
        polynomial = rounded_lower_polynomial(oriented, mesh)
        try:
            positive_transformed_coefficients(polynomial)
        except AssertionError:
            continue
        return sign, mesh, max(polynomial)


def exclude(graph):
    order = len(graph)
    vertices = range(order)
    if all(len(adjacent) == order - 1 for adjacent in graph):
        return "clique", 0
    terms = completion_terms(graph)
    for x, y in combinations(vertices, 2):
        certificate = certify({r: row[x] - row[y] for r, row in terms.items()})
        if certificate:
            return "completion", certificate[2]
    for terminal in vertices:
        candidates = [x for x in vertices if x != terminal]
        for x, y in combinations(candidates, 2):
            certificate = certify({r: c / r for r, c in marked_density_terms(graph, terminal, x, y).items()})
            if certificate:
                return "marked tail", certificate[2]
    return "unresolved", 0


if __name__ == "__main__":
    for order, expected in [
        (5, {"completion": 19, "marked tail": 1, "clique": 1}),
        (6, {"completion": 107, "marked tail": 4, "clique": 1}),
    ]:
        counts = Counter()
        degrees = Counter()
        for graph in representatives(order):
            method, degree = exclude(graph)
            counts[method] += 1
            degrees[method] = max(degrees[method], degree)
            if method == "unresolved":
                print(f"Order {order} unresolved: {graph}.", flush=True)
        assert counts["unresolved"] == 0
        assert counts == expected
        print(f"Order {order}: {dict(counts)}; maximum degrees {dict(degrees)}.", flush=True)
