# A hanging double star with up to nine branch leaves

Let a branch \(A\) of a tree have a central edge \(01\), with \(a\ge1\) leaves at vertex \(0\) and \(b\ge2\) at vertex \(1\). The only edge from the branch to the outside has its branch endpoint at \(0\). Add a nonempty set of edges between the two leaf sets, with at least one leaf at vertex \(1\) receiving no added edge. If \(a+b\le9\), the augmentation changes the finishing matrix. This remains true if the graph outside the branch changes, provided the branch still has only the one connection to a nonempty, connected outside. The claim extends the \((a,b)=(2,3)\) case of the bridge-excursion comparison. [Original question](https://mathoverflow.net/q/519774) · [Bridge-excursion comparison](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8203446988)

Choose an untouched leaf \(y\) at vertex \(1\). A touched leaf \(x\) at the same fork exists because the cross-fork edge set is nonempty. The original tree has a symmetry interchanging \(x,y\) while fixing every outside vertex. Its chance of finishing outside is therefore equal from these two starts. In the augmented graph, use the excursion decomposition at the bridge. For any \(U\subseteq A\), let \(s_z(U)\) denote the probability that the walk starting from \(z\) avoids \(U\) through the first exit. After the initial excursion, each future excursion into \(A\) starts at \(0\), and the outside path determines their number \(N\) before it finishes covering the outside. Conditional on \(N=j\), the difference in chances of finishing outside, from \(x\) minus from \(y\), is
\[
\sum_{U\subseteq A}(-1)^{|U|}(s_x(U)-s_y(U))s_0(U)^j.
\]
Indeed, the walk finishes outside exactly when the initial and the \(j\) future excursion marks collectively cover \(A\). Each summand is the difference of probabilities that the union of those marks avoids \(U\).

The checker relabels \(y\) as the fixed final leaf. The added edges are then an \(a\)-by-\((b-1)\) zero-one matrix. Sorting the row masks quotients by row permutations. Keeping the least sorted row list under all column permutations yields one representative per orbit. The checker independently verifies the orbit count by Burnside's lemma. If a row permutation and a column permutation have cycle lengths \(r_i\) and \(s_j\), their action on cells has \(\sum_{i,j}\gcd(r_i,s_j)\) orbits. A fixed matrix is constant on each such orbit. This counts all matrices, and subtracting one removes the empty addition.

For fixed \(U\), the vector \(s(U)\) vanishes on \(U\) and on its complement solves the Dirichlet system with coefficient matrix the principal restriction of \(L_A+e_0e_0^\mathsf T\) and right-hand side the restriction of \(e_0\). The matrix is positive definite by its energy form and the bridge killing term. If \(0\in U\), every \(s_z(U)\) is zero because exiting requires passing through \(0\). Otherwise the probabilities are given by the first column of the inverse on \(A\setminus U\). The checker computes these columns by exact bordered adjugates. The coefficient sequences agree term for term with the earlier rational Gaussian elimination for four representative patterns.

The checker collects equal geometric bases, orients each comparison by its leading nonzero coefficient, and checks its first finitely many terms. At the last step, it bounds the entire negative part of the sum by the sum of its absolute terms. After dividing out the largest base, the smaller bases lie in \([0,1)\). Thus this bound only decreases at all later steps. A touched leaf gives a strictly negative comparison for every possible \(N\) in each of the 1,192 patterns below. The longest exact prefix before the infinite bound has 13 terms. Averaging over \(N\) therefore gives strictly smaller outside finishing mass from that leaf than from \(y\), contradicting the equality required by the original tree.

| Total branch leaves | Distinct nonempty patterns over ordered fork sizes |
| ---: | ---: |
| 3 | 1 |
| 4 | 4 |
| 5 | 12 |
| 6 | 32 |
| 7 | 87 |
| 8 | 250 |
| 9 | 806 |

The exact checker uses standard-library Python and the geometric sign routine in the sibling-component package. The excursion proof is written above. The finite classification uses integer and rational arithmetic.

~~~sh
for a in $(seq 1 7); do
  for b in $(seq 2 $((9-a))); do
    python3 check_da36_double_star_bridge.py "$a" "$b" || exit
  done
done
~~~

[Checker](check_da36_double_star_bridge.py) · [Exact replay summary](da36-double-star-bridge-replay.txt)

## Consequence for double stars

A double star with at most ten leaves cannot share its finishing matrix with a graph obtained by adding only cross-fork leaf edges. For a putative collision, both forks must remain cut vertices by column support. At either fork, removing it leaves every cross-touched leaf connected to the opposite fork. If all of its leaves were touched, the fork would cease to be a cut vertex. Thus each fork has an untouched leaf. At one fork, choose one untouched leaf as the entire outside across its sole incident edge. The hanging branch now has at most nine leaves, including the untouched leaf at the opposite fork. If the bridge-side fork had only one leaf originally, that leaf could not both stay untouched and support the assumed nonempty cross addition, so the required \(a\ge1\) holds. The branch theorem applies.
