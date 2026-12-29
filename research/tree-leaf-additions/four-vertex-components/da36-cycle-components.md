# Added cycle components of orders four through sixteen change a star’s finishing matrix

If an augmented star has a cycle component of order between four and sixteen in its added graph on the leaves, its finishing matrix differs from the original star's, regardless of the other added components. A triangle is already covered by the clique theorem. Connected added graphs change the center's cut status, so consider a proper cycle component. The proof for orders five through sixteen uses exact integer sign certificates for integrals of marked completion densities. [Clique result](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8201943492) · [Marked density and the four-cycle](da36-four-vertex-components.md)

## The marked density and its tail

Let the added cycle have vertices \(0,1,\ldots,n-1\) in cyclic order. Compare the two initial states \(x=2\) and \(y=1\) for the probability of finishing at \(b=0\). Rescale the Poisson time so the block arrival rate of this component is one. For \(U\) containing \(0\), let \(s_x(U)\) be the probability that the initial block from \(x\) avoids \(U\). Put \(r(U)=1-n^{-1}\sum_x s_x(U)\), and let \(w(U)\) be the probability that a uniform block reaches \(0\) before reset and before any other member of \(U\). As in the four-cycle argument, the difference in the local marked completion densities is
\[
\Delta(t)=\sum_{U\ni0} c(U)e^{-r(U)t},
\qquad
c(U)=(-1)^{|U|-1}(s_2(U)-s_1(U))w(U).
\]
Let \(W(t)\) be the product of completion distribution functions of all other components, in this same clock. They start untouched. The difference of the two full finishing probabilities at \(0\) equals \(\int_0^\infty W(t)\Delta(t)\,dt\). For order four the density difference is already strictly positive. The separate Lean file checks the 33 integer transformed coefficients of the four-cycle polynomial by kernel evaluation and uses no axioms. [Lean sign file](WeissFourCycleMark.lean)

For larger orders it suffices to prove positivity of
\[
T(t)=\int_t^\infty\Delta(u)\,du
=\sum_{U\ni0}\frac{c(U)}{r(U)}e^{-r(U)t}.
\]
Indeed \(W(0)=0\), \(T(t)\to0\) at infinity, and integration by parts gives \(\int_0^\infty W\Delta=\int_0^\infty W'T\). The product \(W\) is differentiable and increasing to one, so \(W'\ge0\) and its integral is one. Strict positivity of \(T\) then gives strict inequality of the finishing probabilities. The original star gives equal probabilities from \(1\) and \(2\).

## Rational evaluation on the cycle

The marked rates can be found without solving a separate full Dirichlet system for each subset. The vertices of \(U\) partition the cycle into gaps of positive edge lengths \(g_1,\ldots,g_k\), starting at \(0\) and following the chosen orientation. For a gap of length \(g\), let \(l_j\) be the probability to reach its left target before its right target and before reset from the \(j\)-th vertex in the gap. The system is \(l_0=1\), \(l_g=0\), and \(3l_j=l_{j-1}+l_{j+1}\) for its interior. Put \(e(g)=\sum_{j=1}^{g-1}l_j\). By reflection the probability of reaching either endpoint from position \(j\) is \(l_j+l_{g-j}\). For the single-target subset, the two endpoint contributions go to the same target. Summing over each gap and over the targets gives
\[
r(U)=\frac{k+2\sum_{i=1}^k e(g_i)}n,
\qquad
w(U)=\frac{1+e(g_1)+e(g_k)}n.
\]
The second expression counts the target at \(0\) itself and contributions from its two adjacent gaps. The remaining factor \(s_2(U)-s_1(U)\) is the probability of reaching either target from position 1 minus the same probability from position 2, computed in the gap or at the target containing each position. The checker compares the complete gap formula to direct Dirichlet elimination for sizes four through eight.

## Exact positivity certificates

Collect each tail exponential by rate and write \(T(t)=\sum_r a_r e^{-rt}\). Let \(r_0\) be the smallest rate with a nonzero coefficient. Choose a positive integer \(D\) and set \(q=e^{-t/D}\). In \(e^{r_0t}T(t)\), round the exponent \(D(r-r_0)\) up when \(a_r>0\) and down when \(a_r<0\). The resulting rational polynomial is a pointwise lower bound for \(0<q\le1\), since increasing an exponent decreases \(q\) raised to that exponent. Clear coefficient denominators by a positive integer. The resulting integer polynomial \(p(q)\), of degree \(N\), is strictly positive because every coefficient of \((1+z)^N p(z/(1+z))\) is strictly positive, verified using the binomial recurrence. The values of \(D\) and the degrees are computed by the attached checker. [Exact checker](check_da36_cycle_components.py)

| Cycle order | \(D\) | Degree |
| ---: | ---: | ---: |
| 5 | 50 | 25 |
| 6 | 50 | 28 |
| 7 | 50 | 32 |
| 8 | 100 | 67 |
| 9 | 200 | 143 |
| 10 | 400 | 297 |
| 11 | 800 | 614 |
| 12 | 1600 | 1257 |
| 13 | 3200 | 2568 |
| 14 | 6400 | 5225 |
| 15 | 12800 | 10608 |
| 16 | 25600 | 21488 |

Original notes and verification code are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
