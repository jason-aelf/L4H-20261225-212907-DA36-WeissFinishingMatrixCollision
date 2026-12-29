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


def branch_difference(edges):
    bridge_exit = 9
    graph = add_edges([set() for _ in range(10)], [*BRANCH, *edges, (0, bridge_exit)])
    lap = laplacian(graph)
    difference = defaultdict(Q)
    for targets in edge_subsets(tuple(range(9))):
        avoidance = harmonic(lap, [bridge_exit, *targets])
        rate = 1 - avoidance[0][0]
        difference[rate] += (-1)**len(targets) * (avoidance[3][0] - avoidance[5][0])
    return {rate: coefficient for rate, coefficient in difference.items() if coefficient}


if __name__ == "__main__":
    assert not branch_difference([])
    for additions, prefix in PATTERNS:
        cert = geometric_sign(branch_difference(additions))
        assert cert == (-1, prefix)
        print(f"{additions}: negative comparison with prefix {prefix}.")
    base = add_edges([set() for _ in range(10)], [*BRANCH, (0, 9)])
    changed = add_edges(base, PATTERNS[1][0])
    p, q = (finishing(laplacian(graph)) for graph in (base, changed))
    assert p[3][9] - p[5][9] == 0
    assert q[3][9] - q[5][9] == -Q(680463716065795681, 15603633919446422850)
    print("The independent full finishing-matrix replay agrees on the ten-vertex example.")
