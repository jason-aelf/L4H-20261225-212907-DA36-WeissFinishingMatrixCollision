# A clique component of added leaf edges changes a star’s finishing matrix

Let \(T\) be a star with \(k\ge 3\) leaves, and let \(G\) be formed by adding edges among the leaves. Write \(D\) for the graph of added edges on the leaf set, including any isolated leaves. Suppose \(D\) is disconnected. If any component of \(D\) is a clique on at least two leaves, then the finishing matrices of \(G\) and \(T\) differ under the fixed labelling. In fact, the same conclusion holds for any component satisfying the one-block probability criterion below. If \(D\) is connected, the center becomes non-cut in \(G\), which already distinguishes the matrices by their zero columns. [DA36 frozen proposition](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/blob/73f3215c87b4a035dd7c85419c8e5f931cc37e50/lean/targets/proposition/Target.lean) · [Earlier cut-incident reconstruction](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8099449801)

## The initial block and uniform finishing

The star has all off-diagonal entries \(1/(k-1)\) in its leaf block, by symmetry. Assume for contradiction that the leaf block of \(G\) is the same.

Use the continuous-time walk having rate one along every incident edge. Its embedded jump chain is the ordinary simple random walk. Restrict the walk starting at a leaf to the order of leaf visits by deleting the time spent at the center. The transitions among the leaves then consist of rate-one moves on the edges of \(D\) and independent rate-one resets to a uniformly sampled leaf, including the present leaf. The resets represent the walk's trips through the center. Since \(D\) is disconnected, covering the leaves requires a trip through the center. Thus the final new leaf is also the final new vertex.

Fix a component \(A\) of \(D\), set \(a=|A|\), and take a start \(x\in A\). Let \(S_x\subseteq A\) be the set visited before the first reset, including \(x\). Let
\[
\rho_x(A)=\Pr(S_x=A).
\]
The future process from the first reset begins at a uniform leaf and is independent of \(S_x\). Since the hypothesized leaf finishing block is uniform off its diagonal, this future process on its own finishes in \(A\) with probability \(a/k\). For the full process the finishing leaf is the last member, outside \(S_x\), of the future first-visit order. Deleting labels in \(A\) cannot convert a future finishing leaf outside \(A\) into one in \(A\). When \(S_x=A\), the full process cannot finish in \(A\) at all. Therefore
\[
\Pr_x^G(\text{finish in }A)\le (1-\rho_x(A))\frac{a}{k}.
\]
Uniformity from \(x\) requires that the expression on the left equal \((a-1)/(k-1)\). A sufficient condition for a contradiction is
\[
\rho_x(A)>\frac{k-a}{a(k-1)}.
\tag{1}
\]

For a clique component with \(a\ge2\), the rate of discovery of a new leaf once \(j\) different leaves in the component have been visited is \(a-j\), independent of the current visited leaf. The rate-one reset clock competes with this discovery clock. Multiplication of the successive probabilities, by the memoryless property, gives
\[
\rho_x(A)=\prod_{j=1}^{a-1}\frac{a-j}{a-j+1}=\frac1a>\frac{k-a}{a(k-1)}.
\]
Thus the criterion excludes any clique component of size at least two, including a single added edge whose endpoints have no other added neighbors.

## A constraint on the mass transferred to an outside leaf

For a component \(A\) and a leaf \(b\notin A\), let \(Y_A\) be the last leaf outside \(A\) in the future first-visit order starting from the first reset. Let \(Z_A\subseteq A\) contain the leaves whose first visits in that order occur after \(Y_A\). Both depend only on the future process. Define \(q_x(U)=\Pr(U\subseteq S_x)\) for \(U\subseteq A\). Starting at \(x\in A\) increases the chance to finish at \(b\), relative to the future process on its own, by exactly
\[
\mathbb E\!\left[\mathbf 1_{\{Y_A=b,\ Z_A\ne\varnothing\}} q_x(Z_A)\right].
\tag{2}
\]
Indeed a future finishing leaf outside \(A\) remains the same for the full process. If the future ends in \(A\), the full process ends at \(b\) precisely when \(Y_A=b\) and the entire tail set \(Z_A\) has been visited in the initial block. Independence of the reset future gives (2). Uniformity would require (2) to equal \(1/(k(k-1))\) for every \(x\in A\) and every outside leaf \(b\). Thus it also implies
\[
\rho_x(A)\,\Pr(Y_A=b,\ Z_A\ne\varnothing)
\le \frac1{k(k-1)}
\le \Pr(Y_A=b,\ Z_A\ne\varnothing),
\tag{3}
\]
using \(\rho_x(A)\le q_x(Z_A)\le1\). If \(B\) is another component, sum (2) or (3) over \(b\in B\) to obtain the corresponding constraint on finishing in \(B\) from outside \(B\). Summing the first inequality of (3) over all outside leaves recovers the necessary upper bound in (1).

These statements leave open the case where all non-singleton components have one-block cover probabilities below (1) and there is no untouched leaf. An untouched leaf is already excluded by the separate sibling-edge argument. [Sibling-edge argument](da36-sibling-additions.md)

## Exact checks

A rational inclusion–exclusion computation verifies the one-block probabilities for clique sizes two through nine. The same checker verifies the within-component inequality against the actual uniform-start finishing probabilities for all 96 labelled star augmentations with three to five leaves whose disconnected added graph has a clique component of size at least two. [Checker](check_da36_star_clique_components.py)

[WeissCliqueBlock.lean](WeissCliqueBlock.lean) checks the clique product and the threshold inequality. The probability argument is given above. The Lean file was verified with Lean 4.35.0 and Mathlib revision `56a005855ea17e0b0958f73ec801ae140b0a1679` using trust level zero, warnings as errors and `leanchecker`.
