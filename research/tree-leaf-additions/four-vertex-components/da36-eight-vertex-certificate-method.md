# Eight-vertex added components and exact block certificates

This continuation uses the same two comparisons as the five- through seven-vertex result. For an augmented star, a completion-distribution certificate compares two initial leaves through the positive-time sign of their component completion difference. A marked-tail certificate instead compares the full finishing probability at a leaf of the component. The finite certificate establishes constant sign by lower bounding an exponential sum with a rational polynomial and checking all transformed integer coefficients. The sibling-tree version uses exact geometric sequences in the number of visits to a designated component, rather than positive-time exponential sums. It applies when the leaves in that component have one tree parent, even when other added components cross parents. [Previous finite component result](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8202779816) · [Sibling proof](da36-general-sibling-components.md)

## Enumeration and faster Dirichlet data

Represent an eight-vertex labelled simple graph by the 28-bit mask of its unordered edges. The C++ generator walks masks in integer order. For each unseen mask, it searches its full orbit under adjacent vertex transpositions, marking each discovered mask. Adjacent transpositions generate all permutations. Consequently each orbit contributes exactly one representative. The connectivity test retains exactly 11,117 masks.

Let \(M=I+L_D\), with \(L_D\) the unit Laplacian of an added component \(D\). For a target set \(U\) let \(S=D\setminus U\). The reset-before-target avoidance vector satisfies \(M[S,S]s_S=\mathbf1\), with zero entries on \(U\). The new solver gets all such vectors using exact integer bordered adjugates. If the old principal block has determinant \(d\) and adjugate \(J\), and bordering attaches column \(c\) and diagonal \(a\), put \(v=Jc\) and \(e=ad-c^\mathsf T v\). Then \(e\) is the bordered determinant and the bordered adjugate has blocks
\[
\begin{pmatrix}(eJ+vv^\mathsf T)/d & -v\\ -v^\mathsf T & d\end{pmatrix}.
\]
This follows by substituting the Schur complement \(e/d\) in the block inverse formula. Every principal block is positive definite. Dividing each row sum of its adjugate by its determinant gives the required avoidance vector.

For the marked target \(b\in U\), the potential for hitting \(b\) before any other target and before reset solves the same principal-block system, with the incidence vector into \(b\) as its right-hand side. Symmetry of the inverse implies that the sum of this potential over \(S\) is \(\sum_{z\sim b}s_z\). Add one for the value at \(b\) itself and divide by the component order to obtain the uniform mark probability. The checker compares both its completion data and marked tails against direct exact Dirichlet elimination on path, cycle, and augmented path examples of orders four through eight.

The continuous scan uses floating-point evaluations only to prioritize which candidate sign certificates to try. For any result it accepts, the positive Bernstein coefficients are verified exactly. The discrete scan uses only rational arithmetic throughout: after orienting a geometric sum by its dominant term, the program tests a finite prefix and then establishes positivity forever once the dominant coefficient exceeds the total absolute mass of the negative terms.

## Replay

Compile and run the standalone generator, then pass the generated masks to the two Python checkers. Each accepts half-open ranges so that long replays can be split without changing the mathematical enumeration.

~~~sh
clang++ -O3 -Wall -Wextra -Werror -std=c++17 da36_order_eight_orbits.cpp -o da36_order_eight_orbits
./da36_order_eight_orbits > da36-order-eight-masks.txt
python3 check_da36_order_eight.py da36-order-eight-masks.txt
python3 check_da36_order_eight_discrete.py da36-order-eight-masks.txt
~~~

The generator and Python scans are independent of the sizes or shapes of the other added components. These are finite component obstructions. Weiss's general question concerning arbitrary connected simple graphs remains open. [Weiss's question](https://mathoverflow.net/q/519774)

## Continuous scan result

All 11,117 connected eight-vertex types passed. The continuous scan accepted 10,246 completion-distribution certificates, 870 marked-tail certificates, and one complete graph. The maximum degrees of the respective integer lower polynomials were 2,487 and 1,834. The complete scan used one unchanged program over 13 disjoint half-open ranges partitioning [0,11117). Every range's final counts sum to its length, no unresolved type appeared, and the aggregate process exited successfully. [Replay summary](da36-order-eight-continuous-replay.txt)

## Discrete scan result

All 11,117 types passed the discrete sibling-component test. There were
11,107 completion certificates, nine marked-tail certificates and one
clique. The maximum finite prefixes were 124 for completion and seven
for the marked tail. The replay used the same disjoint 13 ranges and
the same mask stream. [Replay summary](da36-order-eight-discrete-replay.txt)

Together with the prior small-component and connected-added-graph
exclusions, a nontrivial star collision would require at least two
components of order at least nine, hence at least eighteen leaves.
For general trees, an eight-vertex added component is excluded whenever
its leaves share one parent. Other added components can cross parents.
