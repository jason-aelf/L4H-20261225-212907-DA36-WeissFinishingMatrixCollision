"""Exploratory order-eight search with integer principal-submatrix adjugates."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import exp
from pathlib import Path

from check_da36_five_six_components import certify, completion_terms
from check_da36_small_components import marked_density_terms
from check_da36_tree_collision import add_edges


def subset_avoidance(graph):
    order = len(graph)
    determinant = [1]
    adjugate = [()]
    for mask in range(1, 1 << order):
        vertex = mask.bit_length() - 1
        previous = mask ^ (1 << vertex)
        vertices = [x for x in range(vertex) if previous >> x & 1]
        old_det = determinant[previous]
        old_adj = adjugate[previous]
        incidence = [i for i, x in enumerate(vertices) if x in graph[vertex]]
        product = [-sum(row[i] for i in incidence) for row in old_adj]
        new_det = (len(graph[vertex]) + 1) * old_det + sum(product[i] for i in incidence)
        adj = [
            tuple((new_det * value + p_i * p_j) // old_det for value, p_j in zip(row, product))
            + (-p_i,)
            for row, p_i in zip(old_adj, product)
        ]
        adj.append(tuple(-p for p in product) + (old_det,))
        adjugate.append(tuple(adj))
        determinant.append(new_det)

    for mask, (adj, det) in enumerate(zip(adjugate, determinant)):
        s = [Q(0)] * order
        vertices = [x for x in range(order) if mask >> x & 1]
        for x, row in zip(vertices, adj):
            s[x] = Q(sum(row), det)
        targets = tuple(x for x in range(order) if not (mask >> x & 1))
        yield targets, 1 - sum(s) / order, s


def fast_completion(graph, table):
    order = len(graph)
    terms = defaultdict(lambda: [Q(0)] * order)
    for targets, rate, s in table:
        for x, value in enumerate(s):
            terms[rate][x] += (-1)**len(targets) * value
    return terms


def fast_marked_rows(graph, table, terminal):
    order = len(graph)
    rows = defaultdict(lambda: [Q(0)] * order)
    for targets, rate, s in table:
        if terminal in targets:
            weight = (1 + sum(s[z] for z in graph[terminal])) / order
            factor = (-1)**(len(targets) - 1) * weight / rate
            for x, value in enumerate(s):
                if value:
                    rows[rate][x] += value * factor
    return rows


def fast_marked_tail(graph, table, terminal, first, second):
    rows = fast_marked_rows(graph, table, terminal)
    return {r: row[first] - row[second] for r, row in rows.items() if row[first] != row[second]}


def score(terms):
    nonzero = {r: c for r, c in terms.items() if c}
    if not nonzero:
        return None
    smallest = min(nonzero)
    sign = 1 if nonzero[smallest] > 0 else -1
    if sign * sum(nonzero.values()) <= 0:
        return None
    numeric = [(float(r - smallest), sign * float(c)) for r, c in nonzero.items()]
    margin = min(sum(c * exp(-r * t) for r, c in numeric) for t in (0, 1, 3, 6, 12))
    return margin


def exclusion_certificate(candidates):
    scored = [(margin, i) for i, terms in enumerate(candidates) if (margin := score(terms)) is not None]
    for margin, i in sorted(scored, reverse=True):
        if margin < -1e-9:
            continue
        certificate = certify(candidates[i])
        if certificate:
            return certificate[2]
    return None


def exclude_fast(graph):
    order = len(graph)
    vertices = range(order)
    if all(len(adjacent) == order - 1 for adjacent in graph):
        return "clique", 0
    table = list(subset_avoidance(graph))
    terms = fast_completion(graph, table)
    completion_candidates = [
        {r: row[x] - row[y] for r, row in terms.items()}
        for x, y in combinations(vertices, 2)
    ]
    degree = exclusion_certificate(completion_candidates)
    if degree is not None:
        return "completion", degree
    for terminal in vertices:
        rows = fast_marked_rows(graph, table, terminal)
        candidates = [
            {r: row[x] - row[y] for r, row in rows.items()}
            for x, y in combinations((x for x in vertices if x != terminal), 2)
        ]
        degree = exclusion_certificate(candidates)
        if degree is not None:
            return "marked tail", degree
    return "unresolved", 0


def verify_bordering():
    for order in range(4, 9):
        edges = [(x, x + 1) for x in range(order - 1)]
        for addition in ([], [(0, order - 1)], [(0, 2), (0, 3), (1, 3)]):
            graph = add_edges([set() for _ in range(order)], [*edges, *addition])
            table = list(subset_avoidance(graph))
            assert fast_completion(graph, table) == completion_terms(graph)
            comparison = marked_density_terms(graph, 0, 2, 1)
            assert fast_marked_tail(graph, table, 0, 2, 1) == {r: c / r for r, c in comparison.items()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("masks", type=Path)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=11117)
    args = parser.parse_args()
    if args.start == 0:
        verify_bordering()
    order = 8
    pairs = tuple(combinations(range(order), 2))
    masks = list(map(int, args.masks.read_text().split()))
    assert len(masks) == len(set(masks)) == 11117
    counts = Counter()
    degrees = Counter()
    for i in range(args.start, args.end):
        mask = masks[i]
        graph = add_edges([set() for _ in range(order)], [edge for bit, edge in enumerate(pairs) if mask >> bit & 1])
        method, degree = exclude_fast(graph)
        counts[method] += 1
        degrees[method] = max(degrees[method], degree)
        if method == "unresolved":
            print(f"Unresolved {i} {mask}.", flush=True)
        if (i + 1 - args.start) % 250 == 0:
            print(f"Through {i + 1}: {dict(counts)}, degrees {dict(degrees)}.", flush=True)
    print(f"Range {args.start}:{args.end}: {dict(counts)}, degrees {dict(degrees)}.", flush=True)
