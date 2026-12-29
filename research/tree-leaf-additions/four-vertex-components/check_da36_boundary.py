"""Exact boundary reconstruction tests for finite connected graphs."""

from fractions import Fraction as Q
from itertools import combinations


def inverse_product(matrix, right):
    n = len(matrix)
    combined = [[Q(value) for value in left + rhs] for left, rhs in zip(matrix, right)]
    for i in range(n):
        row = next(j for j in range(i, n) if combined[j][i])
        combined[i], combined[row] = combined[row], combined[i]
        pivot = combined[i][i]
        combined[i] = [value / pivot for value in combined[i]]
        for j, other in enumerate(combined):
            if j != i and (scale := other[i]):
                combined[j] = [a - scale * b for a, b in zip(other, combined[i])]
    return [row[n:] for row in combined]


def laplacian(neighbors):
    return [
        [len(adjacent) if x == y else -int(y in adjacent) for y in range(len(neighbors))]
        for x, adjacent in enumerate(neighbors)
    ]


def harmonic(lap, boundary):
    n = len(lap)
    complement = [v for v in range(n) if v not in boundary]
    system = [[lap[x][y] for y in complement] for x in complement]
    rhs = [[-lap[x][y] for y in boundary] for x in complement]
    interior = dict(zip(complement, inverse_product(system, rhs)))
    return [
        [Q(int(x == y)) for y in boundary] if x in boundary else interior[x]
        for x in range(n)
    ]


def finishing(lap):
    n = len(lap)
    matrix = [[Q(0) for _ in range(n)] for _ in range(n)]
    for size in range(1, n + 1):
        for boundary in combinations(range(n), size):
            sign = (-1)**(size - 1)
            hitting = harmonic(lap, boundary)
            for row in range(n):
                for column, vertex in enumerate(boundary):
                    matrix[row][vertex] += sign * hitting[row][column]
    return matrix


def multiply(left, right):
    columns = tuple(zip(*right))
    return [[sum(a*b for a, b in zip(row, col)) for col in columns] for row in left]


def reached(neighbors, deleted=()):
    available = set(range(len(neighbors))).difference(deleted)
    if not available:
        return set()
    stack = [min(available)]
    visited = set()
    while stack:
        x = stack.pop()
        if x not in visited:
            visited.add(x)
            stack.extend(neighbors[x] & available - visited)
    return visited


def check_graph(neighbors):
    n = len(neighbors)
    all_vertices = range(n)
    lap = laplacian(neighbors)
    p = finishing(lap)
    lp = multiply(lap, p)
    boundary = [x for x in all_vertices if len(reached(neighbors, (x,))) == n - 1]
    assert all(sum(row) == 1 for row in p)
    assert all(
        (any(p[x][y] for x in all_vertices) == (y in boundary)) for y in all_vertices
    )
    for x, y in combinations(all_vertices, 2):
        if n == 2:
            feasible = y in neighbors[x]
        else:
            remaining = set(all_vertices) - {x, y}
            feasible = (
                len(reached(neighbors, (x, y))) == n - 2
                and bool(neighbors[x] & remaining)
                and bool(neighbors[y] & remaining)
            )
        assert (lp[x][y] > 0) == feasible
        assert lp[x][y] == lp[y][x] >= 0
    leaf_matrix = [[p[x][y] for y in boundary] for x in boundary]
    identity = [[int(x == y) for y in boundary] for x in boundary]
    inverse = inverse_product(leaf_matrix, identity)
    recovered = multiply([[row[y] for y in boundary] for row in p], inverse)
    assert recovered == harmonic(lap, boundary)
    return recovered, boundary


def distances(neighbors, root):
    distances = {root: 0}
    queue = [root]
    for x in queue:
        for y in neighbors[x]:
            if y not in distances:
                distances[y] = distances[x] + 1
                queue.append(y)
    return distances


def check_tree(neighbors):
    recovered, leaves = check_graph(neighbors)
    rows = []
    for i, x in enumerate(leaves):
        candidates = [v for v in range(len(neighbors)) if v != x]
        maximizer = max(candidates, key=lambda v: recovered[v][i])
        assert set(neighbors[x]) == {maximizer}
        rows.append([int(i == j) - h for j, h in enumerate(recovered[maximizer])])
    reduced = [row[1:] for row in rows[1:]]
    for i, j in combinations(range(len(leaves)), 2):
        voltages = [(Q(0),)] + inverse_product(
            reduced, [[int(k == i) - int(k == j)] for k in range(1, len(leaves))]
        )
        assert voltages[i][0] - voltages[j][0] == distances(neighbors, leaves[i])[leaves[j]]


def tree_key(neighbors):
    def rooted(x, parent):
        return "(" + "".join(sorted(rooted(y, x) for y in neighbors[x] if y != parent)) + ")"
    return min(rooted(x, -1) for x in range(len(neighbors)))


if __name__ == "__main__":
    connected = 0
    for n in range(2, 6):
        pairs = tuple(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            graph = [set() for _ in range(n)]
            for i, (x, y) in enumerate(pairs):
                if mask >> i & 1:
                    graph[x].add(y)
                    graph[y].add(x)
            if len(reached(graph)) == n:
                check_graph(graph)
                connected += 1
    trees = [[set()]]
    sizes = []
    for n in range(2, 9):
        grown = {}
        for tree in trees:
            for attachment in range(n - 1):
                graph = [set(adjacent) for adjacent in tree] + [{attachment}]
                graph[attachment].add(n - 1)
                grown.setdefault(tree_key(graph), graph)
        trees = list(grown.values())
        sizes.append(len(trees))
        for tree in trees:
            check_tree(tree)
    assert sizes == [1, 1, 2, 3, 6, 11, 23]
    print(f"Boundary formula and invertibility checked on {connected} labelled connected graphs.")
    print(f"Boundary distances reconstructed for all {sum(sizes)} trees of orders 2 to 8.")
