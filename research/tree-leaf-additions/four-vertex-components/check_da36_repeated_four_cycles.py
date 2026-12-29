"""Exact Bernstein certificate for repeated four-cycle leaf components."""

from fractions import Fraction as Q
from math import comb

from check_da36_many_identical_components import completion_expansion, multiply_expansion


def polynomial_power(polynomial, exponent):
    product = {0: Q(1)}
    for _ in range(exponent):
        product = multiply_expansion(product, polynomial)
    return product


def bernstein_coefficients(polynomial):
    degree = max(polynomial)
    normalized = {j: coefficient / comb(degree, j) for j, coefficient in polynomial.items()}
    return [
        sum(coefficient * comb(i, j) for j, coefficient in normalized.items() if j <= i)
        for i in range(degree + 1)
    ]


if __name__ == "__main__":
    completion = completion_expansion(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    assert completion == {
        Q(0): Q(1),
        Q(15, 28): -Q(4),
        Q(3, 4): Q(4),
        Q(5, 6): Q(2),
        Q(11, 12): -Q(4),
        Q(1): Q(1),
    }
    f = {int(84 * rate): coefficient for rate, coefficient in completion.items()}
    g = {int(84 * rate): (1 - rate) * coefficient for rate, coefficient in completion.items() if rate != 1}
    g_fourth = polynomial_power(g, 4)
    f_cube = polynomial_power(f, 3)
    difference = {
        exponent: g_fourth.get(exponent, Q(0)) - f_cube.get(exponent, Q(0))
        for exponent in set(g_fourth) | set(f_cube)
    }
    difference = {exponent: c for exponent, c in difference.items() if c}
    coefficients = bernstein_coefficients(difference)
    assert max(difference) == 308
    assert all(c >= 0 for c in coefficients)
    assert next(i for i, c in enumerate(coefficients) if c) == 45
    assert coefficients[45] == Q(32, 7 * comb(308, 45))
    print(f"All {len(coefficients)} Bernstein coefficients are nonnegative.")
    print(f"Positive coefficients: {sum(c > 0 for c in coefficients)}.")
