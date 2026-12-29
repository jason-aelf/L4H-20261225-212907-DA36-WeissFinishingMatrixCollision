# Leaf additions and the Weiss finishing matrix

- [Boundary reconstruction](da36-boundary-reconstruction.md) gives a probabilistic derivation of previously registered boundary invariants and an electrical proof of tree reconstruction.
- [Tree–graph comparison](da36-tree-collision-reduction.md) gives the leaf trace reduction and excludes an added leaf edge spanning an internal vertex of degree two.
- [Sibling leaf additions](da36-sibling-additions.md) excludes sibling additions with an untouched leaf and perfect matching additions to a star.

- [Clique components of star additions](da36-star-clique-components.md) gives a broader exclusion using the first reset of the leaf trace.
- [Three-vertex path components](da36-star-reset-integrals.md) give a strict comparison via component completion times.

The proofs are in the notes. Exact rational enumeration is available from the same directory using Python with assertions enabled.

```sh
python3 check_da36_boundary.py
python3 check_da36_tree_collision.py
python3 check_da36_sibling_additions.py
```

Original notes and verification code are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
