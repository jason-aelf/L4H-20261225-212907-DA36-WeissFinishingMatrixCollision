"""Exact subset replay of the complete-conductance perturbation formulas."""

from fractions import Fraction as Q
from itertools import combinations


def derivative(order, weights, x, y):
    unmarked = [v for v in range(order) if v not in (x, y)]
    value = Q(0)
    for count in range(len(unmarked) + 1):
        for subset in combinations(unmarked, count):
            boundary = (y, *subset)
            size = len(boundary)

            def source(u):
                return weights(u, y) - sum(Q(weights(u, v), size) for v in boundary)

            total = sum(source(u) for u in range(order) if u not in boundary)
            value += (-1)**count * (source(x) + total / size) / order
    return value


if __name__ == "__main__":
    for order in range(3, 12):
        harmonic = sum(Q(1, k) for k in range(1, order))
        a = [1, -1] + [0] * (order - 2)
        cycle = {(0, 1): 1, (0, 2): -1, (1, 3): -1, (2, 3): 1}

        def vertex_weights(x, y):
            return a[x] + a[y] if x != y else 0

        def balanced_weights(x, y):
            return cycle.get(tuple(sorted((x, y))), 0)

        for x in range(order):
            for y in range(order):
                if x == y:
                    continue
                expected = (1 - harmonic) * ((order - 1) * a[y] + a[x]) / ((order - 1) * (order - 2))
                assert derivative(order, vertex_weights, x, y) == expected
                if order >= 4:
                    expected = (2 * harmonic - order) * balanced_weights(x, y) / (
                        order * (order - 2) * (order - 3)
                    )
                    assert derivative(order, balanced_weights, x, y) == expected
    print("Both derivative formulas match exact subset sums through order 11.")
