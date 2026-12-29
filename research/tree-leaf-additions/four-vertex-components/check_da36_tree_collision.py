"""Exact checks for the DA36 tree collision reduction and boundary trace."""

from itertools import combinations

from check_da36_boundary import finishing, harmonic, laplacian, multiply, reached, tree_key


def edge_subsets(edges):
    for size in range(len(edges) + 1):
        yield from combinations(edges, size)


def add_edges(graph, edges):
    result = [set(adjacent) for adjacent in graph]
    for x, y in edges:
        result[x].add(y)
        result[y].add(x)
    return result


def boundary(graph):
    return [x for x in range(len(graph)) if len(reached(graph, (x,))) == len(graph) - 1]


def check_hitting_ratio(lap, leaves, hitting):
    for x in range(len(lap)):
        if x in leaves or not all(hitting[x]):
            continue
        before_boundary = harmonic(lap, [x] + leaves)
        for z, row in enumerate(hitting):
            assert min(value / denominator for value, denominator in zip(row, hitting[x])) == (
                before_boundary[z][0]
            )


def check_connected_graphs():
    total = 0
    for order in range(2, 6):
        graphs_by_harmonic_measure = {}
        trees = []
        for edges in edge_subsets(tuple(combinations(range(order), 2))):
            graph = add_edges([set() for _ in range(order)], edges)
            if len(reached(graph)) != order:
                continue
            lap = laplacian(graph)
            leaves = boundary(graph)
            hitting = harmonic(lap, leaves)
            check_hitting_ratio(lap, leaves, hitting)
            key = (tuple(leaves), tuple(map(tuple, hitting)))
            value = (graph, edges)
            graphs_by_harmonic_measure.setdefault(key, []).append(value)
            if len(edges) == order - 1:
                trees.append((key, value))
            total += 1
        for key, (tree, edges) in trees:
            leaves = set(key[0])
            for graph, other_edges in graphs_by_harmonic_measure[key]:
                assert set(edges) <= set(other_edges)
                assert all(x in leaves and y in leaves for x, y in set(other_edges) - set(edges))
                assert all(tree[x] == graph[x] for x in range(order) if x not in leaves)
    return total


def trace_laplacian(graph, leaves):
    lap = laplacian(graph)
    return multiply([lap[x] for x in leaves], harmonic(lap, leaves))


def check_leaf_augmentations():
    trees = [[set()]]
    retained = 0
    examined = 0
    for order in range(2, 7):
        grown = {}
        for tree in trees:
            for x in range(order - 1):
                candidate = add_edges(tree + [set()], [(x, order - 1)])
                grown.setdefault(tree_key(candidate), candidate)
        trees = list(grown.values())
        for tree in trees:
            leaves = boundary(tree)
            leaf_pairs = [(x, y) for x, y in combinations(leaves, 2) if y not in tree[x]]
            trace = trace_laplacian(tree, leaves)
            base_p = finishing(trace)
            for edges in edge_subsets(leaf_pairs):
                if not edges:
                    continue
                graph = add_edges(tree, edges)
                examined += 1
                if boundary(graph) != leaves:
                    continue
                retained += 1
                positions = {x: i for i, x in enumerate(leaves)}
                extra = add_edges([set() for _ in leaves], [(positions[x], positions[y]) for x, y in edges])
                adjusted = [
                    [a + b for a, b in zip(base, delta)] for base, delta in zip(trace, laplacian(extra))
                ]
                assert adjusted == trace_laplacian(graph, leaves)
                assert finishing(adjusted) != base_p
    return examined, retained


if __name__ == "__main__":
    checked = check_connected_graphs()
    examined, retained = check_leaf_augmentations()
    print(f"Hitting ratios and shared tree harmonic measures checked on {checked} labelled connected graphs.")
    print(f"Tested {examined} nonempty leaf-edge additions to trees of order at most six.")
    print(f"Of those, {retained} preserved the boundary, and none preserved the finishing matrix.")
