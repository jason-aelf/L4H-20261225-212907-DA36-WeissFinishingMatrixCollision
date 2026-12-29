"""Cross-check order-eight components using exact discrete sibling certificates."""

import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path

from check_da36_order_eight import fast_completion, fast_marked_rows, subset_avoidance
from check_da36_sibling_discrete import geometric_sign
from check_da36_tree_collision import add_edges


def discrete_method(graph):
    vertices = range(len(graph))
    if all(len(adjacent) == len(graph) - 1 for adjacent in graph):
        return "clique", 0
    table = list(subset_avoidance(graph))
    completion = fast_completion(graph, table)
    for x, y in combinations(vertices, 2):
        certificate = geometric_sign({rate: row[x] - row[y] for rate, row in completion.items()})
        if certificate:
            return "completion", certificate[1]
    for terminal in vertices:
        candidates = [x for x in vertices if x != terminal]
        marked = fast_marked_rows(graph, table, terminal)
        for x, y in combinations(candidates, 2):
            certificate = geometric_sign({rate: row[x] - row[y] for rate, row in marked.items()})
            if certificate:
                return "marked tail", certificate[1]
    return "unresolved", 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("masks", type=Path)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=11117)
    args = parser.parse_args()
    masks = list(map(int, args.masks.read_text().split()))
    assert len(masks) == len(set(masks)) == 11117
    vertices = range(8)
    pairs = tuple(combinations(vertices, 2))
    counts = Counter()
    prefixes = Counter()
    for i in range(args.start, args.end):
        mask = masks[i]
        graph = add_edges([set() for _ in vertices], [edge for bit, edge in enumerate(pairs) if mask >> bit & 1])
        method, prefix = discrete_method(graph)
        counts[method] += 1
        prefixes[method] = max(prefixes[method], prefix)
        if method == "unresolved":
            print(f"Unresolved {i} {mask}.", flush=True)
        if (i + 1 - args.start) % 250 == 0:
            print(f"Through {i + 1}: {dict(counts)}, prefixes {dict(prefixes)}.", flush=True)
    print(f"Range {args.start}:{args.end}: {dict(counts)}, prefixes {dict(prefixes)}.", flush=True)
