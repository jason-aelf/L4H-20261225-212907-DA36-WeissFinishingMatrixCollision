"""Exact completion comparisons for a branch with cross-parent leaf additions."""

from collections import defaultdict
from fractions import Fraction as Q

from check_da36_boundary import finishing, harmonic, laplacian
from check_da36_sibling_discrete import geometric_sign
from check_da36_tree_collision import add_edges, edge_subsets


BRANCH = [(0, 1), (0, 2), (1, 3), (1, 4), (1, 5), (2, 6), (2, 7), (2, 8)]
PATTERNS = [
    ([(3, 6)], 7),
    ([(3, 6), (4, 7)], 6),
    ([(3, 6), (3, 7)], 7),
    ([(3, 6), (3, 7), (4, 7)], 7),
    ([(3, 6), (3, 7), (4, 6), (4, 7)], 6),
]


SMALL_BRANCH = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (1, 6)]
SMALL_PATTERNS = [
    ([(2, 4)], 3),
    ([(2, 4), (3, 5)], 3),
    ([(2, 4), (3, 4)], 2),
    ([(2, 4), (2, 5)], 3),
    ([(2, 4), (2, 5), (3, 5)], 2),
    ([(2, 4), (2, 5), (3, 4), (3, 5)], 2),
]


def branch_difference(branch, bridge_exit, first, second, edges):
    graph = add_edges([set() for _ in range(bridge_exit + 1)], [*branch, *edges, (0, bridge_exit)])
    lap = laplacian(graph)
    difference = defaultdict(Q)
    for targets in edge_subsets(tuple(range(bridge_exit))):
        avoidance = harmonic(lap, [bridge_exit, *targets])
        rate = 1 - avoidance[0][0]
        difference[rate] += (-1)**len(targets) * (avoidance[first][0] - avoidance[second][0])
    return {rate: coefficient for rate, coefficient in difference.items() if coefficient}


if __name__ == "__main__":
    for branch, bridge_exit, first, second, patterns in [
        (BRANCH, 9, 3, 5, PATTERNS),
        (SMALL_BRANCH, 7, 4, 6, SMALL_PATTERNS),
    ]:
        assert not branch_difference(branch, bridge_exit, first, second, [])
        for additions, prefix in patterns:
            cert = geometric_sign(branch_difference(branch, bridge_exit, first, second, additions))
            assert cert == (-1, prefix)
            print(f"Branch size {bridge_exit}, {additions}: negative comparison with prefix {prefix}.")
    base = add_edges([set() for _ in range(10)], [*BRANCH, (0, 9)])
    changed = add_edges(base, PATTERNS[1][0])
    p, q = (finishing(laplacian(graph)) for graph in (base, changed))
    assert p[3][9] - p[5][9] == 0
    assert q[3][9] - q[5][9] == -Q(680463716065795681, 15603633919446422850)
    print("The independent full finishing-matrix replay agrees on the ten-vertex example.")
    small = add_edges([set() for _ in range(8)], [*SMALL_BRANCH, (0, 7)])
    augmented = add_edges(small, SMALL_PATTERNS[1][0])
    p, q = (finishing(laplacian(graph)) for graph in (small, augmented))
    assert p[4][7] - p[6][7] == 0
    assert q[4][7] - q[6][7] < 0
    print("The full finishing-matrix check also passes for the eight-vertex template.")
