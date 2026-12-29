"""Exact replay of P3 reset-block coefficients and trace finishing comparisons."""

from fractions import Fraction as Q

from check_da36_boundary import finishing, harmonic, laplacian
from check_da36_tree_collision import add_edges, edge_subsets, trace_laplacian


def check_coefficients():
    cemetery = 3
    graph = add_edges([set() for _ in range(4)], [(0, 1), (1, 2), (0, 3), (1, 3), (2, 3)])
    lap = laplacian(graph)
    terms = {}
    for omitted in edge_subsets((0, 1, 2)):
        avoid = harmonic(lap, [cemetery, *omitted])
        rate = 1 - sum(avoid[x][0] for x in range(3)) / 3
        coefficient = (-1)**len(omitted) * (avoid[0][0] - avoid[1][0])
        terms[omitted] = (rate, coefficient)
    assert terms == {
        (): (Q(0), Q(0)),
        (0,): (Q(8, 15), Q(3, 5)),
        (1,): (Q(2, 3), -Q(1, 2)),
        (2,): (Q(8, 15), -Q(1, 5)),
        (0, 1): (Q(5, 6), Q(0)),
        (0, 2): (Q(8, 9), -Q(1, 3)),
        (1, 2): (Q(5, 6), Q(1, 2)),
        (0, 1, 2): (Q(1), Q(0)),
    }


def check_star(partition, extra_edges):
    size = sum(partition)
    star = add_edges([set() for _ in range(size + 1)], [(x, size) for x in range(size)])
    augmented = add_edges(star, [(0, 1), (1, 2), *extra_edges])
    probabilities = finishing(trace_laplacian(augmented, list(range(size))))
    start = 3
    for other_size in partition[1:]:
        target = range(start, start + other_size)
        assert sum(probabilities[0][x] for x in target) > sum(probabilities[1][x] for x in target)
        start += other_size


if __name__ == "__main__":
    check_coefficients()
    print("All eight P3 Dirichlet coefficients verified by exact rational elimination.")
    check_star((3, 1), [])
    check_star((3, 2), [(3, 4)])
    check_star((3, 3), [(3, 4), (4, 5)])
    check_star((3, 4), [(3, 4), (4, 5), (5, 6)])
    check_star((3, 3, 3), [(3, 4), (4, 5), (6, 7), (7, 8)])
    print("Strict P3 comparison passed for five added graphs through nine star leaves.")
