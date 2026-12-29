"""Compare the exact completion integral with its finishing probability interpretation."""

from collections import defaultdict
from fractions import Fraction as Q

from check_da36_boundary import finishing, harmonic, laplacian
from check_da36_tree_collision import add_edges, edge_subsets, trace_laplacian


def multiply_expansion(left, right):
    terms = defaultdict(Q)
    for rate_x, coefficient_x in left.items():
        for rate_y, coefficient_y in right.items():
            terms[rate_x + rate_y] += coefficient_x * coefficient_y
    return {rate: coefficient for rate, coefficient in terms.items() if coefficient}


def completion_expansion(size, edges):
    graph = add_edges([set() for _ in range(size + 1)], edges)
    graph = add_edges(graph, [(x, size) for x in range(size)])
    lap = laplacian(graph)
    expansion = defaultdict(Q)
    for target in edge_subsets(tuple(range(size))):
        hit = harmonic(lap, [size, *target])
        rate = 1 - sum(hit[x][0] for x in range(size)) / size
        expansion[rate] += (-1)**len(target)
    return {rate: coefficient for rate, coefficient in expansion.items() if coefficient}


def integral(expansion, copies):
    density = {rate: -rate * coefficient for rate, coefficient in expansion.items() if rate}
    product = multiply_expansion(density, density)
    for _ in range(copies - 2):
        product = multiply_expansion(product, expansion)
    return sum(coefficient / rate for rate, coefficient in product.items())


def check_comparison(size, edges, copies):
    leaves = size * copies
    star = add_edges([set() for _ in range(leaves + 1)], [(x, leaves) for x in range(leaves)])
    additions = [(x + size * i, y + size * i) for i in range(copies) for x, y in edges]
    augmented = add_edges(star, additions)
    p = finishing(trace_laplacian(augmented, list(range(leaves))))
    inside = sum(p[x][y] for x in range(size) for y in range(size, 2 * size)) / size
    uniform_start = sum(p[x][y] for x in range(leaves) for y in range(size, 2 * size)) / leaves
    expansion = completion_expansion(size, edges)
    assert inside - uniform_start == integral(expansion, copies)
    return min(rate for rate in expansion if rate), integral(expansion, copies)


if __name__ == "__main__":
    graphs = [
        (2, [(0, 1)], 4),
        (3, [(0, 1), (1, 2)], 3),
        (4, [(0, 1), (1, 2), (2, 3)], 2),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)], 2),
    ]
    for size, edges, copies in graphs:
        rate, actual = check_comparison(size, edges, copies)
        assert rate > Q(1, size)
        print(f"{copies} copies, size {size}: r={rate}; I_m={actual}")
