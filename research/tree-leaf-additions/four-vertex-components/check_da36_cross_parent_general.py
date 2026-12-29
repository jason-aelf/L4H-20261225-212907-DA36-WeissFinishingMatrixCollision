"""Exact long-range cross-parent examples using the leaf trace and full matrices."""

from check_da36_boundary import finishing, laplacian, multiply
from check_da36_tree_collision import add_edges, boundary, trace_laplacian


def check(internal_edges, leaf_edges, additions, x, z, y):
    order = max(max(edge) for edge in [*internal_edges, *leaf_edges]) + 1
    tree = add_edges([set() for _ in range(order)], [*internal_edges, *leaf_edges])
    augmented = add_edges(tree, additions)
    leaves = boundary(tree)
    assert boundary(augmented) == leaves
    tree_matrix = finishing(laplacian(tree))
    tree_lap = trace_laplacian(tree, leaves)
    tree_trace = finishing(tree_lap)
    assert tree_trace == [[tree_matrix[u][v] for v in leaves] for u in leaves]
    assert tree_matrix[x][y] < tree_matrix[z][y]
    added_index_edges = [(leaves.index(u), leaves.index(v)) for u, v in additions]
    added = add_edges([set() for _ in leaves], added_index_edges)
    added_lap = laplacian(added)
    augmented_lap = trace_laplacian(augmented, leaves)
    assert augmented_lap == [[a + b for a, b in zip(r, s)] for r, s in zip(tree_lap, added_lap)]
    obstruction = multiply(added_lap, tree_trace)
    assert any(obstruction[i][j] != obstruction[j][i]
               for i in range(len(leaves)) for j in range(len(leaves)))
    augmented_matrix = finishing(laplacian(augmented))
    assert augmented_matrix != tree_matrix
    print(f"order {order}, target {y}: {tree_matrix[x][y]} < {tree_matrix[z][y]}; "
          "same boundary, changed finishing matrix.")


if __name__ == "__main__":
    check([(0, 1), (1, 2)], [(0, 3), (0, 4), (1, 5), (2, 6), (2, 7)],
          [(3, 6)], 3, 6, 4)
    check([(0, 1), (1, 2)], [(0, 3), (0, 4), (0, 5), (1, 6), (2, 7), (2, 8)],
          [(3, 7), (4, 7), (3, 4)], 3, 7, 5)
    check([(0, 1), (1, 2), (2, 3)], [(0, 4), (0, 5), (1, 6), (2, 7), (3, 8), (3, 9)],
          [(4, 8)], 4, 8, 5)
