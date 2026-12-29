# A tree’s finishing matrix determines its edges incident to internal vertices

Let \(T\) be a finite tree on at least two vertices and \(G\) a finite connected simple graph on the same labelled vertex set. Suppose their finishing matrices agree. In the DA36 thread, auricautolive-cell proved in Lean that the matrix determines every edge incident to a cut vertex. This implies that \(G\) contains every edge of \(T\) and that any additional edge joins two leaves of \(T\). loning then proved in Lean that a single edge change is impossible. The proofs below give a probabilistic derivation of these restrictions in the tree case. Two further consequences are the degree-two obstruction and reduction to a weighted finishing problem on the leaves. [Frozen proposition](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/blob/73f3215c87b4a035dd7c85419c8e5f931cc37e50/lean/targets/proposition/Target.lean) · [Prior cut-incident edge theorem](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8099449801) · [Prior single-edge theorem](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8100763913)

## Hitting an internal vertex before the boundary

Let \(P\) be the common finishing matrix. By the boundary reconstruction result, its nonzero columns identify the common set \(B\) of non-cut vertices, and \(H=P[:,B](P[B,B])^{-1}\) gives the distribution of the first hit on \(B\) for both graphs. In \(T\), the members of \(B\) are exactly the leaves. If \(x\notin B\), the simple path from \(x\) to any leaf \(b\) reaches that leaf without meeting another leaf, so \(H_{xb}>0\). [Boundary reconstruction](da36-boundary-reconstruction.md)

For a graph \(F\) equal to \(G\) or \(T\), each component of \(F-x\) contains a vertex of \(B\). To see this, take a spanning tree of that component together with \(x\) and root it at \(x\). A nonroot leaf of this spanning tree is a non-cut vertex of \(F\), because deleting it leaves the rest of the spanning tree connected and all other components still attach at \(x\).

Write \(\tau_A\) for the first hit of a set \(A\), allowing time zero, and \(\tau_x=\tau_{\{x\}}\). For \(x\notin B\) define the common function
\[
g_x(z)=\min_{b\in B}\frac{H_{zb}}{H_{xb}}.
\]
In each graph \(F\) this is \(\Pr_z^F(\tau_x<\tau_B)\). Indeed the strong Markov property at \(\tau_x\) gives
\[
H_{zb}=\Pr_z^F(\tau_x<\tau_B)H_{xb}
       +\Pr_z^F(\tau_B<\tau_x,\ X_{\tau_B}=b).
\]
For \(z=x\) all ratios equal one. For \(z\ne x\), choose \(b\in B\) in a different component of \(F-x\) from \(z\), using that \(x\) is a cut vertex. Any path to this \(b\) must visit \(x\), so the second term vanishes and attains the minimum. It follows by the first-step equation that \(g_x\) is harmonic off \(B\cup\{x\}\) in each graph.

## Recovering the edges

Suppose \(uv\) is an edge of \(G\) with internal endpoint \(u\) in \(T\) and is absent from \(T\). Take a vertex \(x\) strictly between \(u\) and \(v\) on their path in \(T\). It is internal in \(T\). The component of \(T-x\) containing \(v\) has a leaf \(b\) of \(T\). If \(v\) is itself a leaf, use \(b=v\). The nonnegative function
\[
f(z)=\frac{H_{zb}}{H_{xb}}-g_x(z)
\]
vanishes at \(u\), since the path from \(u\) to \(b\) passes through \(x\) in \(T\). It is positive at \(v\), since the walk in \(T\) can follow the path from \(v\) to \(b\) without hitting \(x\) or another boundary vertex. In \(G\), \(f\) is harmonic at \(u\), which is outside \(B\cup\{x\}\). A nonnegative harmonic function that vanishes at \(u\) vanishes at every neighbor of \(u\). This contradicts \(f(v)>0\).

Now suppose \(u\) is internal in \(T\) and one of its tree neighbors \(v\) is missing as a neighbor in \(G\). Choose a leaf \(b\) in the component of \(T-u\) containing \(v\). Every remaining neighbor \(z\) of \(u\) in \(G\) is a tree neighbor in another component of \(T-u\), because the preceding argument excludes new neighbors. Starting in that other component, a walk in \(T\) can hit one of its leaves before hitting \(u\) with positive probability. Any path from \(z\) to \(b\) passes through \(u\), so
\[
H_{zb}=\Pr_z^T(\tau_u<\tau_B)H_{ub}<H_{ub}.
\]
Since \(G\) is connected, its neighbor set at \(u\) is nonempty. The strict inequality at every neighbor contradicts harmonicity of \(H_{\cdot b}\) at \(u\) in \(G\). This proves equality of the neighbor sets at each internal vertex. When \(T\) has at least three vertices, every tree edge has an internal endpoint. At order two the connected simple graph is unique.

If the path of an added leaf edge goes through a tree vertex of degree two, that edge joins the two components left after deleting the vertex and makes it non-cut in \(G\). This contradicts equality of \(B\).

## A single added leaf edge cannot produce a tree collision

More generally, let two connected simple graphs \(F\) and \(F'\) on at least three vertices differ by adding the edge \(bc\) to \(F\). Write \(L,L'\) for their graph Laplacians and \(P,P'\) for their finishing matrices. The excursion formula in the boundary note expresses \((LP)_{bc}\) as the sum of the products of reciprocal interior degrees over the covering walk prefixes from \(b\) to \(c\) whose interior avoids \(b,c\). The added edge cannot appear in a prefix of this form, because the prefix must have at least one interior step. The interior degrees also do not change. Therefore \((L'P')_{bc}=(LP)_{bc}\). If \(P'=P\), subtracting gives
\[
0=((L'-L)P)_{bc}=P_{bc}-P_{cc}=P_{bc}.
\]
In particular, adding one edge \(bc\) to a vertex \(c\) that was non-cut in \(F\) changes its finishing matrix under this labelling. More generally the same holds when either endpoint is non-cut, by reversing \(b,c\). The bound of two added edges follows for a tree because both endpoints must be leaves.

## Reduced finishing problem on the leaves

The final new vertex from a leaf start is the final first hit of a leaf. Each component of the graph obtained by deleting a cut vertex contains a non-cut vertex, so visiting all leaves requires visiting every cut vertex. Consecutive visits to \(B\) thus give the boundary block \(P[B,B]\) as the finishing matrix of the successive boundary visits. This boundary walk may hold in place. Deleting holds does not change the order of first visits. For a weighted conductance network with Laplacian \(L\), the loop-free boundary walk has off-diagonal conductances \(-(LH)_{bc}\) for distinct \(b,c\in B\): the rate from \(b\) to \(c\) is the sum over first steps from \(b\) of their conductances times the probability of first reaching \(B\) at \(c\) after that step. Normalizing by the sum of these rates gives the next distinct boundary vertex. When the only edits to a tree are added leaf edges, the matrix \(H\) is unchanged, since the transitions at all vertices off \(B\) are identical. The resulting boundary conductance network gains exactly one unit on every added leaf edge, using \(H[B,B]=I\).

The boundary reduction applies to every tree. The DA36 thread independently excludes collisions with at most three non-cut vertices, including the cases of trees with at most three leaves. The general tree-versus-cyclic-graph case remains open. [At most three non-cut vertices](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8200304245)

## Exact checks

An exact rational checker compares harmonic measures across all 771 labelled connected graphs of orders two through five and tests the hitting-ratio formula wherever its denominators are positive. It also enumerates 1,244 nonempty leaf-edge additions to unlabelled trees of orders two through six, keeping a fixed labelling for the leaves of each tree. Of these additions, 339 preserve the boundary, and all 339 change its finishing matrix. These computations do not enter the proof. [Checker](check_da36_tree_collision.py)
