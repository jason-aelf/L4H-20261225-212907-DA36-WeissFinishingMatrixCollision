# Harmonic measures from the finishing matrix, with reconstruction of trees

Let \(G\) be a finite connected simple graph on at least two vertices. Its finishing matrix \(P\) has entry \(P_{xy}\) equal to the probability that simple random walk from \(x\) visits \(y\) last among all vertices. The diagonal is zero and each row sums to one. This is the probability in the frozen DA36 definition: the listed tours are exactly the possible prefixes ending at the first visit to \(y\) when that visit completes the cover. Their events are disjoint, and their probabilities are the products in the admitted sum. Every vertex is eventually visited almost surely by finite irreducibility.

This note gives a probabilistic presentation of known DA36 boundary invariants and an electrical reconstruction proof for trees. In the topic thread, AlyciaBHZ identifies the nonzero columns, and wanghuan-520 verifies the flux criterion, rank formula, first entrance formula, and tree-versus-tree exclusion in Lean. The electrical proof here instead reconstructs the tree from leaf neighbors and its boundary current matrix. [Weiss’s question](https://mathoverflow.net/q/519774) · [Support](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2) · [Flux](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8085889961) · [Rank](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8086454346) · [First entrance](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8086910027) · [Tree reconstruction by ratio ranks](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8087306350)

## Boundary and excursions

Write \(B\) for the set of non-cut vertices, meaning the vertices \(y\) for which \(G-y\) is connected. Then \(B\) is the set of nonzero columns of \(P\). If \(y\) is a cut vertex, a walk avoiding \(y\) cannot visit every other vertex, so its column is zero. Otherwise, for each \(x\ne y\), a finite walk on \(G-y\) can begin at \(x\), visit every vertex of \(G-y\), and end at a neighbor of \(y\). Appending \(y\) gives positive probability.

Use the unit-conductance graph Laplacian \(L\), with \(L_{xx}=\deg(x)\) and \(L_{xz}=-1\) for neighbors \(x,z\). For \(x\ne y\), start by taking a uniformly random step from \(x\) to \(z\). The probability of finishing at \(y\) from \(x\) only requires the walk from \(z\) to visit all vertices other than \(x,y\) before hitting \(y\). Starting afresh at \(z\), the probability \(P_{zy}\) additionally requires a visit to \(x\) before \(y\). Hence
\[
(LP)_{xy}=\deg(x)\Pr_x\bigl(
\text{first hit of \(y\) completes the cover and precedes the positive return to \(x\)}
\bigr).
\tag{1}
\]
In this event its prefix starts at \(x\), ends at \(y\), has no other occurrence of \(x,y\), and visits all vertices. Reversing the prefix preserves its allowed form, now with start \(y\) and finish \(x\). Its probability multiplied by the start degree is the product of reciprocals of the degrees at its interior steps, unchanged by reversal. This proves symmetry of \(LP\). Weiss's MathOverflow comments report the identity \(LP=P^TL\); (1) supplies a positive-event proof and describes its support. [Discussion](https://mathoverflow.net/q/519774)

For \(x\ne y\) the entry in (1) is positive exactly when \(x,y\) are both leaves of some spanning tree of \(G\). At order two both claims hold. At higher orders the existence of an allowed prefix is equivalent to \(G-\{x,y\}\) being connected and to both \(x\) and \(y\) having a neighbor in this complement. One implication reads off the interior of the prefix. For the other, traverse a walk on the connected interior that covers it, starting at a neighbor of \(x\) and ending at a neighbor of \(y\). The same connectivity and attachment condition characterizes existence of a spanning tree with leaves \(x,y\), by taking a spanning tree of the interior and attaching one edge to each endpoint. Conversely deleting two leaves from a spanning tree of order at least three leaves a connected interior and both attachments.

## The rank of the finishing matrix

Let \(J\) be the simple graph on \(B\) obtained by joining vertices that can occur together as leaves of one spanning tree. This auxiliary graph is connected. First, each non-cut vertex \(b\) is a leaf of some spanning tree, by taking a spanning tree of \(G-b\) and adding one edge from \(b\). The leaves of each spanning tree form a clique in \(J\).

All spanning trees can be joined by successive one-edge exchanges. To obtain the next exchange, add an edge of the desired tree absent from the current tree, and delete an edge on the resulting cycle absent from the desired tree. The desired tree has no cycle, so this deletion is possible. For an exchange from \(T\) to \(T'\), if a leaf of \(T\) is not an endpoint of the added edge, its degree remains one in \(T'\) and the two leaf sets intersect. Otherwise every leaf of \(T\) is an endpoint of the inserted edge. A finite tree of order at least two has two or more leaves, so in this case it has exactly two leaves and is a spanning path. Adding the edge whose endpoints are those leaves forms a spanning cycle. Deleting any one edge of this cycle produces a tree whose leaf pair is the edge's two endpoints. Hence all vertices lie in one component of \(J\). Combining the exchange argument with the cliques of leaves gives connectivity in either case.

The cut-vertex columns of \(LP\) vanish. By symmetry their rows vanish as well. On \(B\), \(LP\) has nonnegative off-diagonal entries with positive support exactly \(J\). Its row sums are zero, since \(P\mathbf1=\mathbf1\) and \(L\mathbf1=0\). Thus
\[
-(LP)[B,B]
\]
is the Laplacian of a connected graph with positive weights on \(J\). Its kernel consists of the constants, as follows by expanding its quadratic form as a sum of edge weights times squared differences.

Let \(H_{xb}\) be the probability of first hitting \(B\) at \(b\) from \(x\), and let \(Q=P[B,B]\). Every column of \(P\) is harmonic at cut vertices by the vanishing rows of \(LP\). The uniqueness of harmonic interpolation on a finite connected graph with a nonempty boundary follows from the maximum principle. The identity boundary values \(H[B,B]=I\) therefore yield
\[
P[:,B]=HQ.
\tag{2}
\]
If \(Qc=0\) for a real vector \(c\), then \((LP)[B,B]c=0\) by (2), so \(c\) is constant. Since \(Q\mathbf1=\mathbf1\), this constant must be zero. Thus \(Q\) is invertible. In particular \(P\) has rank \(|B|\) and its entries recover the entire harmonic measure matrix as
\[
H=P[:,B]\,Q^{-1}.
\]
These statements are invariant under simultaneous relabelling of rows and columns.

## Reconstructing a tree

Suppose now that \(G\) is a tree. Its boundary \(B\) consists of the leaves. For each leaf \(b\), let \(w_b\) be its sole neighbor. For \(x\ne b\), any walk from \(x\) to \(b\) must first hit \(w_b\). The strong Markov property at that hit gives
\[
H_{xb}\le H_{w_b b}.
\]
The value on the right is positive. If \(x\notin\{w_b,b\}\), the component of \(G-w_b\) containing \(x\) contains a leaf other than \(b\). To see this, take a vertex of that component at maximal distance from \(w_b\), which has degree one in \(G\). Thus the walk can hit a different leaf before \(w_b\) with positive probability, and the inequality is strict. At order two \(w_b\) is the only candidate. Consequently \(w_b\) is the unique maximizer of column \(b\) of \(H\) among vertices other than \(b\).

For boundary voltages \(u\in\mathbb R^B\), the harmonic extension is \(Hu\). The one incident edge at \(b\) carries current \(u_b-(Hu)_{w_b}\) out of \(b\). Hence \(P\) recovers the boundary current matrix \(\Lambda\), whose \(b\)-th row is \(e_b^T-H[w_b,:]\). This matrix is precisely the restriction to \(B\) of \(LH\). Given two distinct leaves \(b,c\), solve \(\Lambda u=e_b-e_c\) with one prescribed zero voltage. This has a unique solution with that grounding: uniqueness follows by the discrete energy identity, and a solution can be obtained by restricting the solution to the full Laplacian equation with right side \(e_b-e_c\). Then \(Hu\) solves that full equation. In a tree, summing this equation on one side of an edge shows that its current is one along the oriented \(b\)-to-\(c\) path and zero elsewhere. Thus \(u_b-u_c\) is the number of edges on the path, recovering every leaf-to-leaf distance.

For completeness, these distances determine the tree up to isomorphism even in the presence of degree-two subdivisions. Realize each edge as an interval of length one, root the resulting metric tree at a chosen leaf \(b_0\), and draw one interval of length \(d(b_0,b)\) for each other leaf \(b\). Glue its initial segment to that of the interval for \(c\) up to length
\[
\bigl(d(b_0,b)+d(b_0,c)-d(b,c)\bigr)/2.
\]
This is the length of the common initial segment of the two root paths, by the unique-path property. All points lie on some root-to-leaf path. The construction recovers the rooted metric tree, and the vertices are the points at integer distance from the root. Therefore the original tree is recovered as an unweighted graph. In particular a pair of nonisomorphic trees cannot satisfy the admitted matrix equality.

## Exact replay and scope

The independent Python checker computes \(P\) by finite inclusion–exclusion, using exact rational solutions of Dirichlet systems. For a nonempty set \(U\) and \(y\in U\), its term in column \(y\) is \((-1)^{|U|-1}\) times the probability of first hitting \(U\) at \(y\). The exclusion events are the failures to visit a vertex other than \(y\) before first hitting \(y\), so this indeed gives the finishing probability. The checker verifies symmetry and support of (1), invertibility in (2), and recovery of \(H\) on 771 labelled connected graphs of orders two through five. It separately reconstructs the boundary distances for all 47 unlabelled trees of orders two through eight. The general arguments are given in writing. The replay uses exact rational arithmetic and does not formalize them in Lean. [Checker](check_da36_boundary.py)

The original MathOverflow question reports the Lovász–Winkler characterization of the uniform finishing matrix, and subsequent comments report larger finite searches. Those results address collisions with no cut structure or numerical exclusion ranges. The reconstruction here concerns arbitrary trees and the harmonic-measure invariant of arbitrary connected graphs. It does not exclude a collision between a tree and a graph with cycles. [Lovász and Winkler, *A note on the last new vertex visited by a random walk*](https://doi.org/10.1002/jgt.3190170505) · [MathOverflow follow-up](https://mathoverflow.net/q/519774)
