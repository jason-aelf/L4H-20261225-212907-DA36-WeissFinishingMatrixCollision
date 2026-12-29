# No five-, six-, or seven-vertex added component preserves a star’s finishing matrix

Suppose a star is augmented by adding edges among its leaves. If the added graph contains a connected component of order five, six, or seven, the finishing matrix differs from the original star's, regardless of the other added components. Combined with the results for smaller components, every component of a nontrivial star augmentation that preserves the finishing matrix would have at least eight vertices. If the added graph is connected the center becomes non-cut, changing its finishing column, so only proper components require proof. [Sibling obstruction](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8201900415) · [Clique obstruction](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8201943492) · [Three-vertex path obstruction](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2#issuecomment-8202174782) · [Four-vertex component argument](da36-four-vertex-components.md)

## Certificate types

Use the reset block model for the trace on the leaves, with independent Poisson block streams for each added component and a common rescaling so the tested component has unit arrival rate. Fix its component \(A\). For each set \(U\subseteq A\), let \(s_x(U)\) be the probability that the initial block from \(x\) avoids \(U\), and put \(r(U)=1-|A|^{-1}\sum_x s_x(U)\). The checker obtains these probabilities as hitting probabilities for the component with a unit edge from every vertex to an absorbing reset vertex.

The first certificate type compares the completion distribution \(G_{A,x}\) after an initial block from \(x\) with \(G_{A,y}\) after a block from \(y\). Their difference is
\[
\sum_{U\subseteq A}(-1)^{|U|}(s_x(U)-s_y(U))e^{-r(U)t}.
\]
If the difference has strict constant sign at positive times, then the two starting leaves have different probabilities of finishing in any chosen outside component. The integral has the completion density of the chosen outside component and the product of completion distributions of the remaining components as its nonnegative weight. That weight has positive integral by prescribing a finite order of independent blocks. The original star gives equal finishing masses from \(x\) and \(y\). [Completion comparison](../da36-star-reset-integrals.md)

The second type fixes an individual leaf \(b\in A\) and compares two starts \(x,y\ne b\). Let \(w_b(U)\) be the probability from a uniformly started block of hitting \(b\) before both reset and the other vertices of \(U\ni b\). The difference \(\Delta(t)\) of the marked local finishing densities at \(b\) has tail integral
\[
\int_t^\infty \Delta(u)\,du
=\sum_{U\ni b}\frac{(-1)^{|U|-1}(s_x(U)-s_y(U))w_b(U)}{r(U)} e^{-r(U)t}.
\]
This follows from inclusion–exclusion over the unseen set at arrival of the block that completes \(A\), as in the four-cycle argument. If the tail has strict constant sign, integration by parts transfers the sign to the full finishing probabilities at \(b\). The weight after integration by parts is the derivative of the product of the other completion distributions, which is nonnegative and has integral one. Again the original star gives equality from both starts. [Marked density identity](da36-four-vertex-components.md) · [Tail comparison](da36-cycle-components.md)

For either certificate type, multiply the difference by its orientation sign and factor its lowest exponential rate. With \(q=e^{-t/D}\), round the positive-coefficient exponents up and the negative-coefficient exponents down to get a polynomial lower bound for \(0<q\le1\). Clear coefficient denominators by a positive factor. If the resulting polynomial \(p\) has degree \(N\), the checker verifies that each coefficient of \((1+z)^N p(z/(1+z))\) is strictly positive, proving the claimed sign. This step uses integer arithmetic. A complete graph is covered by the clique obstruction without either certificate.

## Exhaustive replay

For each order the checker enumerates the bit masks of all simple graphs on the fixed labelled vertex set. For each mask not yet encountered it marks all relabelings by enumerating every permutation. It then tests connectivity and checks one representative of each connected orbit. For each representative the checker tries exact certificates over the possible starts, target, and positive integer values of \(D\). Every accepted certificate verifies all transformed coefficients. The replay asserts that the unresolved count is zero and verifies the following counts.

| Component order | Connected types | Completion certificates | Marked-tail certificates | Clique |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 21 | 19 | 1 | 1 |
| 6 | 112 | 107 | 4 | 1 |
| 7 | 853 | 845 | 7 | 1 |

The maximum polynomial degrees encountered are 1,975, 2,224, and 2,375 for the completion certificates, and 13, 103, and 820 for the marked-tail certificates, in increasing order of component size. These are finite exact checks over component types. The sizes of the other added components do not enter the certificates or the probability comparison. [Checker for orders five and six](check_da36_five_six_components.py) · [Asserted order-seven runner](check_da36_seven_components.py)

Run `python3 check_da36_five_six_components.py` and `python3 check_da36_seven_components.py` with assertions enabled. Original notes and code are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
