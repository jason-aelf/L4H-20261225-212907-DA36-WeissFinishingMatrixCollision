# Cross-parent leaf additions in a branch with one bridge

Let a tree contain a nine-vertex branch \(A\) joined to the rest by a single bridge at vertex 0. Inside \(A\), vertex 0 joins vertices 1 and 2, the first fork has leaves \(3,4,5\), and the second has leaves \(6,7,8\). Add a nonempty set of leaf edges between the forks, with at least one untouched leaf at each fork. Then the finishing matrix changes. The outside attachment can be any nonempty tree, and it may itself be modified in the augmented graph, provided the bridge remains the only connection from \(A\) to the outside. This is a cross-parent case of the DA36 problem. [Weiss’s question](https://mathoverflow.net/q/519774) · [Previous same-parent result](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8203329041)

## Excursion comparison

Relabel the leaves within each fork so that vertex 3 has an added neighbor and vertex 5 does not. The ordinary tree has an automorphism interchanging 3 and 5 that fixes every vertex outside \(A\); thus the total probability of finishing outside \(A\) is equal from these two starts.

For the augmented graph, collapse \(A\) to a single group. Every visit from outside enters at vertex 0 and returns to the same outside endpoint of the bridge. Its mark is the list of vertices first visited during the excursion before traversing the bridge back outside. The projected outside path is independent of the marks. The initial excursion from vertex 3 or 5 has its own mark, after which the projected outside path starts at the outside endpoint. Let \(N\) be the number of future excursions into \(A\) before the first time every outside vertex has been visited. Each starting state finishes outside \(A\) if and only if its initial mark and these \(N\) future marks together cover \(A\).

For \(U\subseteq A\), write \(s_x(U)\) for the probability of avoiding \(U\) until the first exit along the bridge from \(x\). This solves the usual finite Dirichlet system with value one at the outside bridge endpoint and zero on \(U\). The entry at 0 makes the avoidance probability of a future mark \(s_0(U)\). By inclusion–exclusion, the difference of the two conditional probabilities of covering \(A\) after \(j\) future excursions is
\[
C(j)=\sum_{U\subseteq A}(-1)^{|U|}\bigl(s_3(U)-s_5(U)\bigr)s_0(U)^j.
\]
The resulting difference in the full probabilities of finishing outside \(A\) is \(\mathbb E[C(N)]\).

## Exact sign certificates

Each fork has at least one untouched leaf, so all cross-fork additions fit in a two-by-two rectangle. Up to relabelling leaves at the forks and interchanging the forks, a nonempty set has one of five shapes. The table lists representative edge sets and the exact finite prefixes proving \(C(j)<0\) for every integer \(j\ge0\). The one-edge case here also allows additional changes outside the branch, beyond the hypothesis of the registered DA36 single-edge result. [Registered single-edge obstruction](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8100763913)

| Added cross-fork edges | Number of checked values before the infinite bound |
| --- | ---: |
| \(36\) | 7 |
| \(36,47\) | 6 |
| \(36,37\) | 7 |
| \(36,37,47\) | 7 |
| \(36,37,46,47\) | 6 |

The checker solves the 512 Dirichlet systems for each representative. It groups terms by their rational geometric base, normalizes by the largest base, and orients the leading coefficient positively. After checking the displayed initial values exactly, its leading coefficient exceeds the absolute sum of all negative terms. Those terms decrease in magnitude at all later integers, proving the claimed sign. This uses the same geometric certifier as for sibling additions but a deterministic entry vertex and a single exit edge. For the smallest two-matching example an independent computation of the full finishing matrices gives outside probability difference zero in the tree and \(-680463716065795681/15603633919446422850\) in the augmented graph. [Exact branch checker](check_da36_bridge_branch.py)

## A seven-vertex branch template

Let the hanging branch instead consist of an edge \(01\), with leaves \(2,3\) adjacent to 0 and leaves \(4,5,6\) adjacent to 1. Its bridge to the rest of the tree is at 0. Add any nonempty set of cross-fork leaf edges in the branch, leaving an untouched leaf at vertex 1. The two starts chosen above are now the touched leaf 4 and the untouched leaf 6 on that fork. The block still starts at 0 on each future visit, the exit is always across the outside bridge, and the proof is unchanged.

The order of the forks can no longer be interchanged while fixing the bridge. The two-edge case with a shared endpoint therefore contributes two separate representatives. All six possibilities are checked below.

| Added cross-fork edges | Number of checked values before the infinite bound |
| --- | ---: |
| \(24\) | 3 |
| \(24,35\) | 3 |
| \(24,34\) | 2 |
| \(24,25\) | 3 |
| \(24,25,35\) | 2 |
| \(24,25,34,35\) | 2 |

The smallest attachment adds a single outside leaf at 0. It gives the double star with three leaves at each original fork, where this outside leaf can be chosen to be one not incident to any added edge. The checker also evaluates the complete eight-vertex finishing matrices for the matching pattern.
