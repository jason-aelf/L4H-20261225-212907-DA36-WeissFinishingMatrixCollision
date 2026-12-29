# Obstructions for adding edges between leaves with the same parent

In DA36, a graph having the same finishing matrix as a tree under a fixed vertex correspondence can only differ by extra edges between the leaves. Every edge incident to a cut vertex is already known to be determined by the matrix. This note treats two specific classes of leaf additions. [DA36 discussion and prior Lean cut-incident reconstruction](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8099449801)

## Sibling additions with an untouched leaf

Let \(T\) be an unweighted tree on at least three vertices. Let \(G\) be obtained by adding at least one edge between leaves, and suppose that each added edge joins leaves with the same neighbor in \(T\). If some leaf \(b\) has no incident added edge, the finishing matrices differ.

Use continuous-time walks with independent rate-one edge transitions. The embedded jump chain is simple random walk, so the order of first visits has the same law as for the discrete walk. Group the leaves of \(T\) by their sole tree neighbor, and keep all internal vertices separate. When either walk is at an internal vertex, make their next transition identical, including choosing the same entry leaf whenever the target is a leaf group. While the walks remain in a leaf group, give them a common exponential rate-one exit clock to the shared tree neighbor. The tree walk stays at the entry leaf until the clock rings. The augmented walk may use the added edges inside the group with their independent rate-one transitions. At the exit clock both return to the same internal vertex. The memoryless property verifies the correct continuous-time law for both walks.

Under this coupling every leaf visited by the tree walk is visited no later by the augmented walk. For the untouched leaf \(b\), no added transition has endpoint \(b\), so the two walks first visit it at the same time. Choose an added edge \(uv\) and start the walks at the common parent \(w\) of \(u,v\). If the tree walk finishes at \(b\), the augmented walk also finishes at \(b\), since all vertices other than \(b\) have been visited by that time.

There is strict containment in probability. Prescribe a finite tree walk starting at \(w\) that visits every vertex except \(v,b\), then enters leaf \(u\), returns to \(w\), and follows the tree path to \(b\). This is possible because deleting the distinct leaves \(v,b\) leaves a connected subtree. The projected walk together with its chosen group entry leaves follows this prescription with positive probability. Condition on those choices and require the added transition from \(u\) to \(v\) before the exit clock during the prescribed visit to \(u\). This also has positive probability. In this event the augmented walk has visited every vertex before or at the first hit of \(b\), while the tree walk still misses \(v\) at that hit. Consequently
\[
P_G(w,b)>P_T(w,b).
\]

## Perfect-matching additions to a star

Let \(T\) be a star with \(k=2m\) leaves, \(m\ge 2\), and let \(G\) add a perfect matching on the leaves. Fix a leaf \(a\) and let \(a'\) be its matching partner. The star's leaf-to-leaf finishing probabilities are \(1/(k-1)\) between distinct leaves, by permutation symmetry and because the center cannot be last.

In the augmented graph, restrict the walk to the order of visits to leaves. It is equivalent to a process with rate-one resets to a uniformly chosen leaf (including the current leaf) and rate-one flips to the matching partner, with resets and flips independent. Indeed, on the leaf visit clock, stepping to the center has rate one and is followed by a uniformly chosen leaf. The elapsed time at the center is immaterial to the order of leaf visits. The center necessarily has been visited before the walk can cover both distinct matching pairs. The terminal leaf of the trace is therefore the terminal vertex of the full walk.

Divide the process into blocks, each from its reset until the next reset, with an initial block starting at \(a\). A block starts at its reset leaf and visits its partner with probability \(1/2\), because the first flip occurs before the next reset with that probability. Blocks after the initial block have independent uniform start labels and independent marks specifying whether the partner is visited. The durations of these blocks have no further effect on their ordered visited sets. If the initial block visits \(a'\), that leaf cannot finish because another matching pair remains unvisited. Otherwise the set visited in its matching pair is just \(\{a\}\), while every other pair is untouched.

Given this initial failure, generate the subsequent block labels equivalently as the ordered merged events of independent rate-one Poisson processes, one process for each matching pair. At an event, choose one of the pair's two leaves uniformly and choose the independent partner-visit mark with probability \(1/2\). The superposition gives the original independent uniform pair choices in their original order. Completion of the pair \(\{a,a'\}\) occurs at the first event seeing \(a'\), an exponential clock of rate \(3/4\). For every other pair, fix one endpoint. Its first appearance is also exponential of rate \(3/4\), and the pair cannot complete before that endpoint is seen. All these first-appearance clocks are independent because they use distinct Poisson streams. If \(a'\) is the finishing leaf, its clock is larger than every fixed-endpoint clock for the other pairs. The probability that the first of \(m\) independent identically distributed continuous clocks is the largest is \(1/m\). Multiplying by the initial failure probability yields
\[
P_G(a,a')\le\frac{1}{2m}<\frac{1}{2m-1}=P_T(a,a').
\]

These arguments impose different restrictions on possible tree collisions. The case of a general nonempty set of leaf additions with no untouched leaves and components larger than matched pairs is unresolved here.

## Exact checks

The companion checker verified the strict inequality at every relevant parent and untouched leaf for 291 sibling-edge augmentations of trees through order six. It also computed the partner probabilities in the matched stars with 4, 6, 8 and 10 leaves as \(3/14\), \(152/1155\), \(67/715\) and \(350573/4849845\), respectively. These checks use exact rational inclusion–exclusion and the boundary trace for the matched stars. [Checker](check_da36_sibling_additions.py) · [Boundary trace](da36-tree-collision-reduction.md)
