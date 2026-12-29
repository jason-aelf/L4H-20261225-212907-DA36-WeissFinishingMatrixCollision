"""Exact checks for selected configurations of added sibling edges."""

from fractions import Fraction
from itertools import combinations

from check_da36_boundary import finishing, laplacian, tree_key
from check_da36_tree_collision import add_edges, boundary, edge_subsets, trace_laplacian


def sibling_additions():
    trees = [[set()]]
    checked = 0
    for order in range(2, 7):
        grown = {}
        for tree in trees:
            for parent in range(order - 1):
                candidate = add_edges(tree + [set()], [(parent, order - 1)])
                grown.setdefault(tree_key(candidate), candidate)
        trees = list(grown.values())
        if order < 3:
            continue
        for tree in trees:
            leaves = boundary(tree)
            parents = {x: next(iter(tree[x])) for x in leaves}
            edges = [(x, y) for x, y in combinations(leaves, 2) if parents[x] == parents[y]]
            tree_p = finishing(laplacian(tree))
            for additions in edge_subsets(edges):
                untouched = set(leaves) - {x for edge in additions for x in edge}
                if not additions or not untouched:
                    continue
                graph = add_edges(tree, additions)
                graph_p = finishing(laplacian(graph))
                for x, _ in additions:
                    assert all(graph_p[parents[x]][b] > tree_p[parents[x]][b] for b in untouched)
                checked += 1
    return checked


def star_matchings():
    matched = []
    for leaves in (4, 6, 8, 10):
        center = leaves
        tree = add_edges([set() for _ in range(leaves + 1)], [(x, center) for x in range(leaves)])
        augmented = add_edges(tree, [(i, i + 1) for i in range(0, leaves, 2)])
        star_p = finishing(trace_laplacian(tree, list(range(leaves))))
        augmented_p = finishing(trace_laplacian(augmented, list(range(leaves))))
        assert augmented_p[0][1] <= Fraction(1, leaves) < star_p[0][1]
        assert star_p[0][1] == Fraction(1, leaves - 1)
        matched.append((leaves, str(augmented_p[0][1])))
    return matched


if __name__ == "__main__":
    print(f"Strict comparison verified on {sibling_additions()} untouched-leaf sibling augmentations.")
    for leaves, probability in star_matchings():
        print(f"{leaves}-leaf star with perfect matching: partner finishing probability {probability}.")
