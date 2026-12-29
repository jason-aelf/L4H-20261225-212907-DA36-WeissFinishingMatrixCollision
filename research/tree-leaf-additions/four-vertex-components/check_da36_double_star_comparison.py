"""Exact first-step replay for opposite-fork starting leaves on a double star."""

from fractions import Fraction

from check_da36_boundary import finishing, laplacian
from check_da36_tree_collision import add_edges, boundary, trace_laplacian


def center_probabilities(max_a, max_b):
    """Use remaining unseen leaf counts, excluding the designated A-side target."""
    from_a = {}
    from_b = {}
    for i in range(max_a + 1):
        for j in range(max_b + 1):
            discover_a = i * from_a.get((i - 1, j), 0)
            discover_b = j * from_b.get((i, j - 1), 0)
            successful_hit = int(i == j == 0)
            from_a[i, j] = Fraction(
                (j + 1) * (discover_a + successful_hit) + discover_b,
                (i + 2) * (j + 1) - 1,
            )
            from_b[i, j] = (discover_b + from_a[i, j]) / (j + 1)
    return from_a, from_b


if __name__ == "__main__":
    from_a, from_b = center_probabilities(59, 60)
    for a in range(2, 61):
        for b in range(1, 61):
            assert from_a[a - 2, b] < from_b[a - 1, b - 1], (a, b)
    print("Strict exact inequality for all 3540 ordered fork sizes in 2 <= a <= 60, 1 <= b <= 60.")
    for a, b in [(2, 1), (2, 2), (2, 5), (3, 3), (4, 3), (4, 4)]:
        a_leaves = range(2, 2 + a)
        b_leaves = range(2 + a, 2 + a + b)
        graph = add_edges([set() for _ in range(2 + a + b)],
                          [(0, 1), *((0, x) for x in a_leaves), *((1, x) for x in b_leaves)])
        matrix = finishing(laplacian(graph))
        p, q = matrix[3][2], matrix[2 + a][2]
        assert (p, q) == (from_a[a - 2, b], from_b[a - 1, b - 1])
        print(f"{a},{b}: {p} < {q}; independent full-matrix match.")

    graph = add_edges([set() for _ in range(10)],
                      [(0, 1), (0, 2), (0, 3), (0, 4), (4, 5),
                       (1, 6), (1, 7), (1, 8), (8, 9)])
    changed = add_edges(graph, [(2, 6), (2, 3), (6, 7)])
    leaves = [2, 3, 5, 6, 7, 9]
    assert boundary(graph) == boundary(changed) == leaves
    matrix = finishing(laplacian(graph))
    condensed = finishing(trace_laplacian(graph, leaves))
    assert condensed == [[matrix[x][y] for y in leaves] for x in leaves]
    left, right = matrix[2][5], matrix[6][5]
    assert left == Fraction(4496719, 15825810)
    assert right == Fraction(856657, 2434740)
    assert left < right
    assert finishing(laplacian(changed)) != matrix
    print(f"Subdivided arms: {left} < {right}; boundary, trace and changed matrix checked.")

    graph = add_edges([set() for _ in range(11)],
                      [(0, 1), (0, 2), (1, 3), (0, 4), (0, 10), (1, 5),
                       (2, 6), (2, 7), (3, 8), (3, 9)])
    changed = add_edges(graph, [(4, 5), (10, 5)])
    leaves = [4, 5, 6, 7, 8, 9, 10]
    assert boundary(graph) == boundary(changed) == leaves
    matrix = finishing(laplacian(graph))
    condensed = finishing(trace_laplacian(graph, leaves))
    assert condensed == [[matrix[x][y] for y in leaves] for x in leaves]
    left, right = matrix[4][6], matrix[5][6]
    assert left < right
    assert finishing(laplacian(changed)) != matrix
    print(f"Four branching vertices: {left} < {right}; boundary, trace and changed matrix checked.")
