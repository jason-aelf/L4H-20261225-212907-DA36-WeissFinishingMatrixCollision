"""Assert the exact sign certificates for all seven-vertex connected added components."""

from collections import Counter

from check_da36_five_six_components import exclude, representatives


if __name__ == "__main__":
    counts = Counter()
    degrees = Counter()
    for graph in representatives(7):
        method, degree = exclude(graph)
        assert method != "unresolved", graph
        counts[method] += 1
        degrees[method] = max(degrees[method], degree)
    assert counts == {"completion": 845, "marked tail": 7, "clique": 1}
    assert degrees == {"completion": 2375, "marked tail": 820, "clique": 0}
    print(f"Order seven: {dict(counts)}; maximum degrees {dict(degrees)}.")
