"""Rational Bernstein lower certificates for marked cycle completion tails."""

from collections import defaultdict
from fractions import Fraction as Q
from math import ceil, floor, lcm

from check_da36_boundary import inverse_product
from check_da36_small_components import marked_density_terms, positive_transformed_coefficients
from check_da36_tree_collision import add_edges, edge_subsets


def gap_probabilities(length):
    """Hitting the left endpoint before the right endpoint or a rate-one reset."""
    system = [[3 if i == j else -int(abs(i - j) == 1) for j in range(length - 1)] for i in range(length - 1)]
    rhs = [[int(i == 0)] for i in range(length - 1)]
    return [Q(1), *(row[0] for row in inverse_product(system, rhs)), Q(0)]


def cycle_density_terms(order):
    left = [None] + [gap_probabilities(length) for length in range(1, order + 1)]
    gap_sum = [None] + [sum(values[1:-1], Q(0)) for values in left[1:]]

    def either_endpoint(length, position):
        return left[length][position] + left[length][length - position]

    result = defaultdict(Q)
    for tail in edge_subsets(tuple(range(1, order))):
        targets = (0, *tail)
        gaps = [y - x for x, y in zip(targets, (*tail, order))]
        first, last = gaps[0], gaps[-1]
        if first == 1:
            difference = 1 - either_endpoint(gaps[1], 1)
        else:
            difference = either_endpoint(first, 1) - either_endpoint(first, 2)
        if difference:
            rate = (len(gaps) + 2 * sum(gap_sum[length] for length in gaps)) / order
            mark = (1 + gap_sum[first] + gap_sum[last]) / order
            result[rate] += (-1)**len(tail) * difference * mark
    return {rate: coefficient for rate, coefficient in result.items() if coefficient}


def rounded_lower_polynomial(tail_terms, mesh):
    minimum_rate = min(tail_terms)
    scale = lcm(*(coefficient.denominator for coefficient in tail_terms.values()))
    rounded = defaultdict(int)
    for rate, coefficient in tail_terms.items():
        exponent = (ceil if coefficient > 0 else floor)(mesh * (rate - minimum_rate))
        rounded[exponent] += int(scale * coefficient)
    return {exponent: c for exponent, c in rounded.items() if c}


if __name__ == "__main__":
    for size in range(4, 9):
        edges = [(x, (x + 1) % size) for x in range(size)]
        graph = add_edges([set() for _ in range(size)], edges)
        assert cycle_density_terms(size) == marked_density_terms(graph, 0, 2, 1)
    print("Gap formula agrees with direct Dirichlet elimination for sizes 4–8.")
    for size, mesh in enumerate((50, 50, 50, 100, 200, 400, 800, 1600, 3200, 6400, 12800, 25600), start=5):
        terms = {r: c / r for r, c in cycle_density_terms(size).items()}
        polynomial = rounded_lower_polynomial(terms, mesh)
        positive_transformed_coefficients(polynomial)
        print(f"C{size}: degree {max(polynomial)}, mesh {mesh}.")
