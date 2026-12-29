# A leaf edge across distinct parents changes a tree’s finishing matrix

Let \(T\) be a finite tree with at least three vertices, and let \(G\) be obtained by adding edges between its leaves. If one added edge joins leaves with different tree parents, then \(T\) and \(G\) have different finishing matrices under the original labelling. Other added edges may occur anywhere among the leaves. [Weiss's question](https://mathoverflow.net/q/519774)

## Reduction by symmetric flux

Let \(D\) be the graph of added edges on the leaves of \(T\). Suppose the finishing matrices agree, and write \(Q\) for the common leaf block. Column support identifies the non-cut vertices, so each internal vertex of \(T\) remains cut in \(G\). For the graph Laplacian \(L\) and finishing matrix \(P\), the product \(LP\) is symmetric by the cover-prefix reversal identity. Subtracting that identity for \(T\) and \(G\), then restricting to the leaves, gives \(L_DQ=Q^\mathsf TL_D\). Each indicator of a \(D\) component \(C\) satisfies \(L_D\mathbf1_C=0\). Hence \(L_DQ\mathbf1_C=0\). By the quadratic form of \(L_D\), \(Q\mathbf1_C\) is constant on every \(D\) component. [Public flux identity](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8085889961) · [Boundary reduction and column support](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8201900415)

Choose a cross-parent added edge \(xz\), and let \(A\) be the tree parent of \(x\). Let \(O\) be the component of \(T-A\) containing \(z\), and let \(w\) be the unique neighbor of \(A\) in \(O\). All vertices of \(O\) are connected in \(G-A\). Every component of \(T-A\) contains a leaf of \(T\): a vertex at maximum distance from \(A\) in that component is one. If every \(D\) component met \(O\), each original leaf outside \(O\) would connect to \(O\) in \(G-A\) through its \(D\) component, and every other remaining vertex would follow a tree path to such a leaf or to \(O\). This would make \(G-A\) connected. Since \(A\) remains cut, there is a \(D\) component \(C\) disjoint from \(O\). It contains neither \(x\) nor \(z\), since \(xz\) joins them in \(D\) and \(z\in O\). It follows that
\[
\sum_{y\in C}P_T(x,y)=\sum_{y\in C}P_T(z,y).
\]
We obtain a contradiction by proving a strict pointwise inequality for the summands.

There are at least two original leaves in \(O\). If \(z\) were its only such leaf, \(O\) would be a path from \(w\) to \(z\), because any additional branch away from \(A\) would contain another original leaf. As the parents of \(x,z\) differ, \(w\ne z\). The vertex \(w\) would have degree two in \(T\), and the added edge \(xz\) would connect the two components of \(T-w\) in \(G-w\), making \(w\) non-cut. This contradicts column support. [Degree-two obstruction](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8201900415)

## Compare an ordinary start and a start with a preliminary excursion

Fix \(y\in C\). Run the original tree walk in continuous time with rate one on every edge, and record the time local to \(A\). Assign an independent rate-one Poisson clock to each edge incident to \(A\). Whenever a clock rings, take that edge, run the walk until it returns to \(A\), and record the ordered leaf visits during this excursion as its mark. Each excursion is finite almost surely. The marks for one edge are independent copies of its excursion law, independent of the local clocks and of the marks from other edges. This follows by the strong Markov property at each return. Deleting the real durations of excursions preserves the order of their marks, including the order of visits within a mark.

Use the clocks for edges other than \(Ax,Aw\) to determine the first mark that visits \(y\), with local time \(s\). Then \(0<s<\infty\) almost surely. Let \(F\) be the event that these marks have already covered every leaf outside \(O\) other than \(x,y\) when \(y\) is first hit. The portion of the final mark up to that first hit is included. This event has positive probability: take a finite walk from \(A\) that visits all these other leaves without touching \(x,y\) or entering \(O\), returns to \(A\), and then follows the tree path to \(y\). Deleting \(O,x,y\) leaves a connected tree containing \(A\), so the required initial walk exists and every prescribed finite sequence of edges has positive probability. Visiting all original leaves forces a visit to every vertex of the tree, so reaching \(y\) last among leaves is precisely finishing at \(y\).

Condition on those clocks and marks, and assume \(F\). The number \(N\) of excursions into \(O\) before local time \(s\) is Poisson of mean \(s\), independent of their marks. Each such excursion begins with \(A\to w\), then runs from \(w\) until the first visit to \(A\). Let \(M_1,M_2,\ldots\) be a sequence with this mark law, independent of \(N\). Let \(J\) be the first number of these marks that collectively cover all original leaves in \(O\) other than \(z\). This is an almost surely finite, positive integer. Each specified leaf has positive chance of being visited in one excursion. There is at least one such leaf, by the preceding cut argument.

From \(x\), the walk begins with a deterministic first move back to \(A\), and \(x\) is already seen. Finishing at \(y\) requires \(N\ge J\) and requires that some mark through \(M_N\) visit \(z\). Its conditional probability is strictly less than \(\Pr(N\ge J)\). Indeed, with strictly positive probability \(N=1\) and \(M_1\) covers every specified \(O\) leaf other than \(z\) while avoiding \(z\). To obtain that mark, walk from \(w\) inside the connected tree \(O-z\), visit all its original leaves other than \(z\), return to \(w\), and then take \(w\to A\). Here \(w\ne z\) follows from the distinct-parent hypothesis.

From \(z\), the walk cannot reach \(A\) without first hitting \(w\). By the Markov property, the part after its first hit of \(w\) up to its first visit to \(A\) has the same mark law as each subsequent \(O\) excursion. This provides a preliminary \(O\) mark independent of the local clocks at \(A\) and of all later marks. The prefix before hitting \(w\) may visit additional leaves. Also \(z\) has already been visited. Thus \(N+1\ge J\) suffices to cover \(O\) using these independent marks, and its conditional probability of finishing at \(y\) is at least
\[
(1-e^{-s})\Pr(N+1\ge J).
\]
The extra factor is the independent chance that the Poisson clock for \(Ax\) rings before \(s\). The initial path from \(z\) to \(A\) cannot visit \(x\) or \(y\) because both lie outside \(O\).

For \(N\) Poisson of mean \(s>0\), the shifted factorial-series bound gives, for every \(k\ge0\),
\[
\frac{\Pr(N\ge k)}{\Pr(N=k)}
=\sum_{j\ge0}s^j\frac{k!}{(k+j)!}\le e^s.
\]
Equivalently, \(\Pr(N\ge k+1)\le(1-e^{-s})\Pr(N\ge k)\). Average at \(k=J-1\), which is independent of \(N\), to obtain
\[
\Pr(N\ge J)\le(1-e^{-s})\Pr(N+1\ge J).
\]
The smaller probability from \(x\) is strict on \(F\), and outside \(F\) both finishing probabilities are zero. Averaging gives \(P_T(x,y)<P_T(z,y)\) for every \(y\in C\), contradicting the flux consequence. The previous Lean auxiliary verifies the shifted series inequality. The excursion and flux reductions above are mathematical proofs. [Lean series bound](WeissDoubleStarComparison.lean)

## Remaining case and consequences

Any collision with a tree must therefore add only edges between leaves with a common parent. If any original leaf is untouched, the same-parent coupling excludes a collision. Otherwise every added component is nontrivial and must have at least nine vertices by the sibling-component obstruction. If the tree has more than one leaf parent then at least two components are required, so at least eighteen leaves are necessary. If there is just one leaf parent the tree is a star, and preservation of the cut center requires at least two components, again giving eighteen leaves. Consequently every tree of at most seventeen leaves is determined by its finishing matrix among finite connected simple graphs. [Cut-incident reconstruction](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8099449801) · [Same-parent untouched-leaf result](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8201900415) · [Eight-vertex sibling obstruction](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8203514651)

The companion checker independently computes the full original and augmented matrices, verifies the unit update on the leaf trace, and checks the asymmetry of \(L_DQ_T\). Its boundary-preserving examples have eight, nine, and ten vertices. They include parent distances two and three, and the nine-vertex example has both cross-parent and same-parent additions. For the distance-three example, the original two finishing probabilities at the selected pure-component leaf are \(1245749/8953560\) and \(6381673/23279256\), in increasing order. [Exact replay](check_da36_cross_parent_general.py)
