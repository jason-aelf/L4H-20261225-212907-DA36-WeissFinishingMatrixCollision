"""Exact one-block cover probabilities and the clique-component obstruction."""

from fractions import Fraction
from itertools import combinations

from check_da36_boundary import finishing, harmonic, laplacian, reached
from check_da36_tree_collision import add_edges, edge_subsets, trace_laplacian


def cover_before_reset(component):
    order = len(component)
    cemetery = order
    augmented = add_edges(component + [set()], [(x, cemetery) for x in range(order)])
    lap = laplacian(augmented)
    probabilities = [Fraction(0) for _ in component]
    for omitted in edge_subsets(tuple(range(order))):
        term = harmonic(lap, [cemetery, *omitted])
        sign = (-1)**len(omitted)
        for x in range(order):
            probabilities[x] += sign * term[x][0]
    return probabilities


def check_clique_cover():
    for order in range(2, 10):
        clique = [set(range(order)) - {x} for x in range(order)]
        assert cover_before_reset(clique) == [Fraction(1, order)] * order


def clique_components(graph):
    unseen = set(range(len(graph)))
    while unseen:
        component = reached(graph, set(range(len(graph))) - unseen)
        unseen -= component
        if len(component) >= 2 and all(len(graph[x]) == len(component) - 1 for x in component):
            yield component


def check_star_cases():
    checked = 0
    for order in range(3, 6):
        center = order
        star = add_edges([set() for _ in range(order + 1)], [(x, center) for x in range(order)])
        for edges in edge_subsets(tuple(combinations(range(order), 2))):
            added = add_edges([set() for _ in range(order)], edges)
            if len(reached(added)) == order:
                continue
            components = tuple(clique_components(added))
            if not components:
                continue
            graph = add_edges(star, edges)
            p = finishing(trace_laplacian(graph, list(range(order))))
            for component in components:
                uniform_start = sum(
                    sum(p[x][y] for y in component) for x in range(order)
                ) / order
                for x in component:
                    assert sum(p[x][y] for y in component) <= (
                        (1 - Fraction(1, len(component))) * uniform_start
                    )
            assert any(p[x][y] != Fraction(1, order - 1) for x, y in combinations(range(order), 2))
            checked += 1
    return checked


if __name__ == "__main__":
    check_clique_cover()
    print("One-block clique cover probabilities verified for clique sizes 2 through 9.")
    print(f"Exact finishing probability comparisons passed for {check_star_cases()} star augmentations.")
