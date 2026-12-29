"""Exact geometric certificates for cross-fork augmentations of hanging double stars."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, permutations
from math import factorial, gcd

from check_da36_sibling_discrete import geometric_sign


def representatives(a, active_b):
    """One bipartite edge mask per row/column permutation, excluding the empty mask."""
    column_permutations = []
    for permutation in permutations(range(active_b)):
        column_permutations.append([
            sum(((mask >> i) & 1) << j for i, j in enumerate(permutation))
            for mask in range(1 << active_b)
        ])
    rows = list(range(1 << active_b))
    for matrix in combinations_with_replacement(rows, a):
        if matrix[-1] and all(matrix <= tuple(sorted(perm[r] for r in matrix))
                              for perm in column_permutations):
            yield matrix



def cycle_lengths(permutation):
    unseen = set(range(len(permutation)))
    lengths = []
    while unseen:
        first = cursor = min(unseen)
        length = 0
        while True:
            unseen.remove(cursor)
            length += 1
            cursor = permutation[cursor]
            if cursor == first:
                break
        lengths.append(length)
    return tuple(sorted(lengths))


def expected_orbit_count(a, active_b):
    def cycle_types(n):
        return Counter(cycle_lengths(p) for p in permutations(range(n)))

    # Each pair of cycles of lengths r and s has gcd(r, s) orbits on cells.
    fixed_sum = sum(
        left_count * right_count * 2**sum(gcd(r, s) for r in left for s in right)
        for left, left_count in cycle_types(a).items()
        for right, right_count in cycle_types(active_b).items()
    )
    group_size = factorial(a) * factorial(active_b)
    assert fixed_sum % group_size == 0
    return fixed_sum // group_size - 1


def graph_and_starts(a, b, matrix):
    order = 2 + a + b
    edges = [(0, 1)]
    edges.extend((0, x) for x in range(2, 2 + a))
    edges.extend((1, x) for x in range(2 + a, order))
    edges.extend((2 + i, 2 + a + j) for i, row in enumerate(matrix)
                 for j in range(b - 1) if row >> j & 1)
    graph = [set() for _ in range(order)]
    for x, y in edges:
        graph[x].add(y)
        graph[y].add(x)
    touched = [x for x in range(2 + a, order) if len(graph[x]) > 1]
    return graph, touched


def branch_avoidance(graph):
    """Avoidance before the rate-one exit at root 0, using bordered adjugates."""
    order = len(graph)
    determinants = [1]
    adjugates = [()]
    for mask in range(1, 1 << order):
        v = mask.bit_length() - 1
        prev = mask ^ (1 << v)
        vertices = [x for x in range(v) if prev >> x & 1]
        d = determinants[prev]
        adj = adjugates[prev]
        nbr = [i for i, x in enumerate(vertices) if x in graph[v]]
        u = [-sum(row[i] for i in nbr) for row in adj]
        e = (len(graph[v]) + (v == 0)) * d + sum(u[i] for i in nbr)
        new_adj = [
            tuple((e * value + p * q) // d for value, q in zip(row, u)) + (-p,)
            for row, p in zip(adj, u)
        ]
        new_adj.append(tuple(-p for p in u) + (d,))
        adjugates.append(tuple(new_adj))
        determinants.append(e)

    for mask in range(1, 1 << order, 2):
        s = [Fraction(0)] * order
        vertices = [x for x in range(order) if mask >> x & 1]
        for x, row in zip(vertices, adjugates[mask]):
            s[x] = Fraction(row[0], determinants[mask])
        yield (-1)**(order - len(vertices)), s


def certify(a, b, matrix):
    graph, touched = graph_and_starts(a, b, matrix)
    rows = {x: defaultdict(Fraction) for x in touched}
    for sign, s in branch_avoidance(graph):
        rate = 1 - s[0]
        for x in touched:
            rows[x][rate] += sign * (s[x] - s[-1])
    return next(((x, bound) for x in touched
                 if (bound := geometric_sign(rows[x]))), None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("a", type=int)
    parser.add_argument("b", type=int)
    args = parser.parse_args()
    if args.a < 1 or args.b < 2:
        parser.error("expected a >= 1 and b >= 2")
    counts = Counter()
    prefixes = Counter()
    for matrix in representatives(args.a, args.b - 1):
        cert = certify(args.a, args.b, matrix)
        if cert is None:
            print(f"Unresolved {matrix}", flush=True)
            counts["unresolved"] += 1
        else:
            _, (sign, prefix) = cert
            counts[sign] += 1
            prefixes[sign] = max(prefixes[sign], prefix)
    assert sum(counts.values()) == expected_orbit_count(args.a, args.b - 1)
    print(f"Fork sizes {args.a},{args.b}: certificates {dict(counts)}, max prefixes {dict(prefixes)}.")
    if counts["unresolved"]:
        raise SystemExit(1)
    if args.a + args.b <= 9:
        assert set(counts) == {-1}
