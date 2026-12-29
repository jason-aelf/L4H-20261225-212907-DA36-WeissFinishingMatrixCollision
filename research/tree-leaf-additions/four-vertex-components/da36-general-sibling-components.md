# Small added components distinguish trees under sibling leaf additions

Let \(T\) be a tree with at least three vertices, and let \(G\) be obtained by adding at least one edge between leaves. Form the added graph \(D\) on the leaves, including isolated leaves. Suppose that all leaves of one component \(A\) of \(D\) have the same tree parent. If \(A\) is a clique of order at least two, a component of order two through seven, or a cycle of order at most sixteen, then the augmentation changes the finishing matrix. Added edges outside \(A\) may connect leaves with different parents. The exclusion of an isolated untouched leaf proved earlier requires that all added edges be between siblings. [Earlier untouched-leaf sibling obstruction](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8201900415)

## Projected walk and blocks

Let \(w_A\) be the common tree parent of all vertices of \(A\). Collapse just \(A\) to one group and keep all other vertices separate. In the continuous-time walk with rate one per edge, visits from \(w_A\) to \(A\) occur at rate \(|A|\), and the entry leaf is uniform in \(A\). While the walk is in \(A\), it leaves for \(w_A\) with a rate-one clock independent of its rate-one edge moves inside \(A\). There are no added edges from \(A\) to other leaves because it is a component of \(D\). Conditional on the projected path, the successive \(A\) marks are independent uniform-start killed walks inside \(A\), each recording its order of first visits. In \(T\) the mark consists of the entry leaf alone. From an initial leaf \(x\in A\), the first mark starts at \(x\) and the projected walk resumes at \(w_A\).

If all leaves belong to \(A\), their common parent is the center of a star and its cut status changes. It suffices to consider a proper \(A\). The analysis compares cover events for the full vertex set and does not require the cut status of other vertices to remain unchanged.

In a projected walk from \(w_A\), let \(N\) count visits to \(A\) before the first time all vertices outside \(A\) have been visited. That stopping point is determined by the projected path and never occurs during an \(A\) block, except that the return from a block can mark the parent's first visit. Count a block ending at that return as completed. Conditional on the projected path, \(N\) is an integer independent of the successive \(A\) marks. It has the same law after the initial mark from any start \(x\in A\) as it has from \(w_A\), within the same graph: during that initial mark no outside vertex has been visited, and then the walk first arrives at \(w_A\). From \(w_A\) there is positive probability that \(N=0\): delete the leaves of \(A\), traverse a finite walk through the connected remaining tree, and prescribe those original edges before the next step into \(A\).

## Clique components

Let \(A\) be a clique of size \(a\ge2\), and write \(p_j\) for the probability its first \(j\) independent uniform marks have failed to cover \(A\). Use \(p_j^T,p_j^G\) for the respective original and augmented block laws. If the current unseen set has size \(h\ge1\), the tree walk completes \(A\) in the next mark with probability at most \(1/a\), and it completes with probability zero when \(h=a\). Thus \(p_{j+1}^T\ge(1-1/a)p_j^T\), strictly for \(j=0\).

In the augmented graph, the next block starts in the unseen set with probability \(h/a\). A complete graph visit then sees all remaining \(h-1\) unseen labels before reset with probability \(1/h\), since the successive probabilities telescope as the discovery rate counts the unseen labels. If instead it starts outside the unseen set, the same probability is \(1/(h+1)\). The total completion probability is
\[
\frac ha\frac1h+\left(1-\frac ha\right)\frac1{h+1}
=\frac{a+1}{a(h+1)}\ge\frac1a.
\]
Hence \(p_{j+1}^G\le(1-1/a)p_j^G\).

From \(w_A\), the probability of finishing in \(A\) is the expectation of \(p_N\). From a uniformly chosen leaf of \(A\), an extra independent initial mark changes this expectation to \(p_{N+1}\). Permutation symmetry within \(A\) makes the latter the same from each particular leaf \(x\). Moreover, starting from \(w_A\) the total finishing mass in \(A\) is shared equally by all \(a\) labels, and from \(x\) it is shared equally among the \(a-1\) other labels. For any \(b\in A\setminus\{x\}\), it follows that \(P_T(x,b)>P_T(w_A,b)\), by the positive probability of \(N=0\), whereas \(P_G(x,b)\le P_G(w_A,b)\). Equality of the two finishing matrices is impossible.

## Geometric certificates for other components

Fix \(A\) of size \(a\ge3\). For \(U\subseteq A\), let \(s_x(U)\) be avoidance of \(U\) in the initial mark from \(x\), and let \(r(U)=1-a^{-1}\sum_x s_x(U)\) be its hit probability in a uniform \(A\) mark. For starts \(x,y\in A\), after \(j\) future marks the difference of their probabilities of completing \(A\) is
\[
C_{x,y}(j)=\sum_{U\subseteq A}(-1)^{|U|}(s_x(U)-s_y(U))(1-r(U))^j.
\]
If \(C_{x,y}\) has strict constant sign for every integer \(j\ge0\), then \(\mathbb E[C_{x,y}(N)]\) has the same sign. This is the difference in their probabilities of finishing outside \(A\). The original tree gives equal outside probabilities from these sibling starts.

A second comparison fixes \(b\in A\) and starts \(x,y\ne b\). Let \(w_b(U)\) be the probability that a uniform block hits \(b\) before reset and before every other vertex of \(U\ni b\). The difference of probabilities that the \(b\)-marked completion occurs after the first \(j\) future marks is
\[
M_{x,y,b}(j)=
\sum_{U\ni b}\frac{(-1)^{|U|-1}(s_x(U)-s_y(U))w_b(U)}{r(U)}(1-r(U))^j.
\]
Indeed, immediately before mark \(i+1\), avoidance of \(U\) has probability \(s_x(U)(1-r(U))^i\). Inclusion–exclusion on the unseen set and the within-mark order gives the factor \((-1)^{|U|-1}w_b(U)\), as for the marked density. Summing over \(i\ge j\) gives the geometric denominator because \(r(U)>0\). Possible completion during the initial mark cannot finish the whole tree because there are vertices outside \(A\). The difference of their full finishing probabilities at \(b\) is \(\mathbb E[M_{x,y,b}(N)]\). Again the ordinary tree gives equality by symmetry.

Both sequences have the form \(\sum_r c_r(1-r)^j\), with rational coefficients obtained by the same finite Dirichlet systems as for the star. For a sign certificate let \(r_0<1\) be the least rate with a nonzero coefficient, orient so \(c_{r_0}>0\), and divide by \((1-r_0)^j\). The other bases lie in \([0,1)\). The tester evaluates a finite prefix exactly, then checks that the dominant coefficient strictly exceeds the sum of absolute values of the negative terms at the end of that prefix. Every negative term decreases in absolute value thereafter, and the remaining terms are nonnegative. This supplies the sign for all \(j\ge0\).

The exact enumeration uses one connected representative from each orbit under vertex permutations. Cliques use the preceding closed-form proof. The following other certificates passed, where the prefix is the largest number of checked values before the infinite sign bound within each certificate family.

| Component order | Completion | Marked tail | Clique | Maximum completion prefix | Maximum marked prefix |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 1 | 0 | 1 | 2 | 0 |
| 4 | 4 | 1 | 1 | 3 | 1 |
| 5 | 19 | 1 | 1 | 9 | 2 |
| 6 | 107 | 4 | 1 | 17 | 5 |
| 7 | 850 | 2 | 1 | 54 | 6 |

For cycle components of order four through sixteen, every marked tail has a strictly positive comparison for starts \(2,1\) and target \(0\). The finite prefixes are \(1,2,3,4,5,6,7,9,10,12,13,15,16\), respectively. Singletons are covered by the untouched-leaf theorem and order two by the clique argument. These computations establish the stated exclusions whenever the certified component consists of siblings, regardless of how edges elsewhere are added. [Exact checker](check_da36_sibling_discrete.py)

An independent full-vertex calculation checks both the three-vertex path and clique comparisons on an eight-vertex two-parent tree with added edges crossing the two parents. One set of cross-parent edges preserves the other parent's cut status and a second set removes it. [Cross-parent exact examples](check_da36_sibling_examples.py)
