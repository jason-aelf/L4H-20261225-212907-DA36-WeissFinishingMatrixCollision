"""Exact certificates for excluding noncomplete four-vertex added components."""

from collections import defaultdict
from fractions import Fraction as Q
from math import lcm

from check_da36_boundary import finishing, harmonic, laplacian
from check_da36_repeated_four_cycles import bernstein_coefficients
from check_da36_tree_collision import add_edges, edge_subsets, trace_laplacian


COMPONENTS = {
    "path": ([(0, 1), (1, 2), (2, 3)], 0, 1, 800),
    "claw": ([(0, 1), (0, 2), (0, 3)], 1, 0, 175),
    "paw": ([(0, 1), (1, 2), (2, 0), (0, 3)], 3, 0, 36575),
    "diamond": ([(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], 1, 0, 1485),
}
CYCLE = [(0, 1), (1, 2), (2, 3), (3, 0)]


def avoidance_table(edges):
    cemetery = 4
    graph = add_edges([set() for _ in range(5)], [*edges, *((x, cemetery) for x in range(4))])
    lap = laplacian(graph)
    table = {}
    for targets in edge_subsets((0, 1, 2, 3)):
        avoid = harmonic(lap, [cemetery, *targets])
        row = [avoid[x][0] for x in range(4)]
        table[targets] = (1 - sum(row) / 4, row)
    return table


def integer_polynomial(terms):
    terms = {rate: coefficient for rate, coefficient in terms.items() if coefficient}
    minimum_rate = min(terms)
    base = lcm(*(rate.denominator for rate in terms))
    scale = lcm(*(coefficient.denominator for coefficient in terms.values()))
    return {int(base * (rate - minimum_rate)): int(scale * c) for rate, c in terms.items()}


def positive_transformed_coefficients(poly):
    degree = max(poly)
    choose = [0] * len(poly)
    for i in range(degree + 1):
        for j, exponent in enumerate(poly):
            if i >= exponent:
                choose[j] = 1 if i == exponent else choose[j] * (degree - i + 1) // (i - exponent)
        assert sum(value * c for value, c in zip(choose, poly.values())) > 0


def check_outside_comparison():
    for name, (edges, x, y, expected_degree) in COMPONENTS.items():
        terms = defaultdict(Q)
        for target, (rate, avoid) in avoidance_table(edges).items():
            terms[rate] += (-1)**len(target) * (avoid[x] - avoid[y])
        poly = integer_polynomial(terms)
        assert max(poly) == expected_degree
        positive_transformed_coefficients(poly)
        augmented = add_edges([set() for _ in range(6)], [*edges, *((z, 5) for z in range(5))])
        p = finishing(trace_laplacian(augmented, list(range(5))))
        assert p[x][4] > p[y][4]
        print(f"{name}: positive transformed coefficients through degree {expected_degree}.")


def marked_density_terms(graph, terminal, first, second):
    order = len(graph)
    cemetery = order
    augmented = add_edges(graph + [set()], [(x, cemetery) for x in range(order)])
    lap = laplacian(augmented)
    tail_vertices = tuple(x for x in range(order) if x != terminal)
    terms = defaultdict(Q)
    for tail in edge_subsets(tail_vertices):
        hit = harmonic(lap, [terminal, cemetery, *tail])
        rate = 1 - sum(hit[x][1] for x in range(order)) / order
        mobius = (-1)**len(tail) * sum(hit[x][0] for x in range(order)) / order
        terms[rate] += (hit[first][1] - hit[second][1]) * mobius
    return {rate: coefficient for rate, coefficient in terms.items() if coefficient}


def check_four_cycle():
    b, opposite, adjacent = 0, 2, 1
    graph = add_edges([set() for _ in range(4)], CYCLE)
    terms = marked_density_terms(graph, b, opposite, adjacent)
    assert terms == {Q(15, 28): Q(15, 196), Q(3, 4): -Q(3, 16), Q(5, 6): Q(5, 36), Q(11, 12): -Q(1, 36)}
    coefficients = bernstein_coefficients({int(84 * rate) - 45: coefficient for rate, coefficient in terms.items()})
    assert min(coefficients) == Q(1, 7056)
    for additional_leaves, extra in [(1, []), (2, [(4, 5)]), (4, [(x + 4, y + 4) for x, y in CYCLE])]:
        leaves = 4 + additional_leaves
        augmented = add_edges([set() for _ in range(leaves + 1)], [*CYCLE, *extra, *((x, leaves) for x in range(leaves))])
        p = finishing(trace_laplacian(augmented, list(range(leaves))))
        assert p[opposite][b] > p[adjacent][b]
    print("Cycle: all 33 Bernstein coefficients positive; minimum 1/7056.")


if __name__ == "__main__":
    check_outside_comparison()
    check_four_cycle()
