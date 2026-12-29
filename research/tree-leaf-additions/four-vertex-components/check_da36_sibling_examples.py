"""Replay sibling-block comparisons with other added edges crossing tree parents."""

from fractions import Fraction as Q

from check_da36_boundary import finishing, laplacian
from check_da36_tree_collision import add_edges


if __name__ == "__main__":
    parent = 6
    tree = add_edges([set() for _ in range(8)], [
        (0, 6), (1, 6), (2, 6), (3, 6), (6, 7), (4, 7), (5, 7),
    ])
    p = finishing(laplacian(tree))
    outside = range(3, 8)
    for other_edges in ([(3, 4)], [(3, 4), (3, 5)]):
        path = add_edges(tree, [(0, 1), (1, 2), *other_edges])
        clique = add_edges(path, [(0, 2)])
        path_p = finishing(laplacian(path))
        clique_p = finishing(laplacian(clique))
        assert sum(p[0][b] - p[1][b] for b in outside) == 0
        assert sum(path_p[0][b] - path_p[1][b] for b in outside) > 0
        assert p[0][2] - p[parent][2] > 0
        assert clique_p[0][2] - clique_p[parent][2] <= 0
        assert (clique_p[4][7] > Q(0)) == (len(other_edges) == 2)
    print("Cross-parent examples passed with and without preserving the other cut vertex.")
