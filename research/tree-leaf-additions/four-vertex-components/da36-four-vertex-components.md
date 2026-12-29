# No four-vertex added component preserves the finishing matrix of a star

Let \(G\) be an augmented star and \(D\) its graph of added leaf edges. If \(D\) has a connected four-vertex component, then the finishing matrix changes, regardless of the other added components. Together with the clique and three-vertex path results, this shows that every component of the added graph of a putative star collision has at least five vertices. An isolated leaf is excluded by the sibling argument. If the whole added graph is connected, the center becomes non-cut and already changes the column support. It suffices to work with a proper four-vertex component \(A\). [Sibling theorem](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8201900415) · [Clique theorem](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8201943492) · [Three-vertex path theorem](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8202174782)

## Nonregular four-vertex components

The connected four-vertex simple graphs are the path, claw, paw, four-cycle, diamond, and complete graph. With three edges the graph is a tree, leaving the path and claw. With four edges it has one cycle, leaving the four-cycle and a triangle with a pendant leaf (the paw). With five edges it is the diamond and with six the complete graph. The clique result already covers the complete graph.

Let \(G_{A,x}(t)\) be the completion distribution of the copy \(A\) after preapplying its first block from \(x\), with time rescaled so its future block arrival rate is one. For \(U\subseteq A\), let \(s_x(U)\) denote the probability that the walk from \(x\) avoids \(U\) before reset. If \(x\notin U\),
\[
(1+\deg_A(x))s_x(U)=1+\sum_{z\sim_A x}s_z(U),
\]
and \(s_x(U)=0\) on \(U\). Put \(r(U)=1-|A|^{-1}\sum_x s_x(U)\). The difference from two initial leaves is
\[
G_{A,x}(t)-G_{A,y}(t)=\sum_{U\subseteq A}(-1)^{|U|}(s_x(U)-s_y(U))e^{-r(U)t}.
\]
Label the four vertices \(0,1,2,3\). The following table gives one positive difference for each nonregular component. The accompanying exact checker computes the rates and the sign certificate directly from these edge lists.

| Component | Edges | \((x,y)\) | Factored polynomial degree |
| --- | --- | --- | ---: |
| Path | \(01,12,23\) | \((0,1)\) | 800 |
| Claw | \(01,02,03\) | \((1,0)\) | 175 |
| Paw | \(01,12,20,03\) | \((3,0)\) | 36575 |
| Diamond | \(01,12,23,30,02\) | \((1,0)\) | 1485 |

To certify the sign, let \(L\) clear the rate denominators, set \(q=e^{-t/L}\), and factor the lowest power of \(q\) from the difference. Clear the coefficient denominators by a positive factor and write the remaining integer polynomial as \(p(q)=\sum_jc_jq^j\) of degree \(N\). The checker finds that every coefficient of
\[
(1+z)^N p(z/(1+z))
=\sum_{i=0}^N z^i\sum_{j\le i}c_j\binom{N-j}{i-j}
\]
is strictly positive. The checks use successive integer binomial coefficients from \(\binom nk=\binom n{k-1}(n-k+1)/k\). Thus \(G_{A,x}>G_{A,y}\) at every positive time. For any other component \(B\), integrating this difference against the density of \(B\)'s completion and the completion distribution functions of all further components shows that the two starts have different chances to finish in \(B\). The ordinary star gives equal chances.

## The four-cycle

Uniform starting vertices in a four-cycle are equivalent under symmetry, so compare finishing probabilities at an individual leaf inside the copy instead. Set \(b=0\), \(x=2\) opposite \(b\), and \(y=1\) adjacent to \(b\). For \(Z\ni b\) let \(w(Z,b)\) be the probability that a uniformly started block visits all of \(Z\), with \(b\) its last first visit in \(Z\). This mark records the visit order within a single killed walk.

Starting from \(x\), the probability that the unseen set within \(A\) is exactly \(Z\) just before time \(t\) is
\[
\sum_{U\supseteq Z}(-1)^{|U|-|Z|}s_x(U)e^{-r(U)t}.
\]
The event that no vertex of \(U\) has been seen requires both initial-block avoidance and future avoidance for all blocks through time \(t\). Inclusion–exclusion over the other unseen vertices gives the formula. At a rate-one block arrival, multiply this by \(w(Z,b)\) and sum over \(Z\ni b\) to obtain the density of finishing at \(b\) within this component. Any atom at time zero is irrelevant, since other components have not been visited during the initial block. The coefficient at rate \(r(U)\) of the density difference from \(x\) and \(y\) is accordingly
\[
(s_x(U)-s_y(U))\sum_{b\in Z\subseteq U}(-1)^{|U|-|Z|}w(Z,b).
\]
The alternating sum has a simpler form. On a block that reaches \(b\), let \(W\) be the set visited before its first hit of \(b\). The term for \(Z\) is supported exactly when \(Z\setminus\{b\}\subseteq W\). The alternating sum over those subsets is zero unless \(W\cap(U\setminus\{b\})=\varnothing\), in which case it is \((-1)^{|U|-1}\). Thus the sum equals \((-1)^{|U|-1}\) times the uniform-start probability of hitting \(b\) before reset and before any other member of \(U\). This is a Dirichlet problem on the original component with the reset vertex adjoined.

Solving these systems and collecting equal rates gives
\[
\frac{15}{196}q^{45}-\frac{3}{16}q^{63}+\frac{5}{36}q^{70}-\frac1{36}q^{77},
\qquad q=e^{-t/84}.
\]
After removing \(q^{45}\), its degree-32 Bernstein coefficients on \([0,1]\) are positive, with minimum \(1/7056\). The checker obtains this minimum from the exact formula \(b_i=\sum_{j\le i}c_j\binom{i}{j}/\binom{32}{j}\). Thus the density of finishing at \(b\) within the four-cycle is strictly larger from \(x\) than from \(y\) at every positive time. Multiplying by the independent completion probabilities of the other components and integrating gives \(P_G(x,b)>P_G(y,b)\), which differs from the original star.

The checker independently compares exact trace finishing probabilities for all four outside-component examples and for three examples containing an added four-cycle. These replays use fraction arithmetic and evaluate the sign certificates without numerical sampling. [Checker](check_da36_small_components.py)

Run `python3 check_da36_small_components.py` from this directory. The original notes and code are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
