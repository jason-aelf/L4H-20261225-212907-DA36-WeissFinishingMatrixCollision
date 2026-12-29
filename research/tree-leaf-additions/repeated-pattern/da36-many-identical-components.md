# Sufficiently many copies of a fixed added component change a star’s finishing matrix

Fix any finite connected graph \(A\) of order \(a\ge2\). For an integer \(m\ge2\), take a star on \(ma\) leaves and add edges so that its added leaf graph consists of \(m\) disjoint copies of \(A\). For all sufficiently large \(m\) the augmented star has a different finishing matrix. The proof uses the component completion identity from the DA36 star reduction. [DA36 discussion](https://github.com/lean4human/L4H-20261225-212907-DA36-WeissFinishingMatrixCollision/issues/2) · [Component completion identity](../da36-star-reset-integrals.md)

## The necessary identity

Use independent rate-one Poisson streams for the components. A common rate change from \(1/m\) to one rescales time and hence preserves the block order. Each event in a stream carries an independent uniform-start reset block of its component. Let \(F\) be the completion distribution of such a stream, with density \(f=F'\). If the leaf finishing matrix were uniform off its diagonal, the exact component completion identity would require
\[
I_m:=\int_0^\infty f(t)^2 F(t)^{m-2}\,dt = \frac1{m(ma-1)}.
\tag{1}
\]
Indeed, a uniform starting leaf in one designated component preapplies one independent block there. Its completion distribution changes from \(F\) to \(F+f\), by the exponential first-arrival decomposition for a rate-one stream. Consequently the probability of finishing in a different designated component increases by \(I_m\). Uniform finishing requires the increase \(a/(ma-1)-a/(ma)=1/(m(ma-1))\).

## Tail of the completion distribution

For a nonempty subset \(U\) of the vertex set of \(A\), let \(r(U)\) be the probability that one uniform-start reset block visits at least one vertex of \(U\). It is positive because the block's starting vertex is uniform. For each particular vertex \(v\), \(r(\{v\})>1/a\), because one may also start at a neighbor of \(v\) and take the edge to \(v\) before the reset. If \(|U|\ge2\) and \(v\in U\), then \(r(U)>r(\{v\})\): choose a start in \(U\setminus\{v\}\) and reset before the first edge move. Thus the minimum
\[
r=\min_v r(\{v\})>1/a
\]
is attained among singleton subsets only.

The block stream has probability \(e^{-r(U)t}\) of avoiding \(U\) through time \(t\), by Poisson thinning. By inclusion–exclusion,
\[
1-F(t)=\sum_{\varnothing\ne U\subseteq V(A)}(-1)^{|U|+1}e^{-r(U)t}.
\]
Let \(d\) be the number of vertices that attain the minimum \(r\). The leading term of this finite expansion is \(d e^{-rt}\). Differentiating gives that \(f(t)\) has leading term \(rd e^{-rt}\). Therefore
\[
\lim_{t\to\infty}\frac{f(t)}{1-F(t)}=r.
\tag{2}
\]

## Limit of the completion integral

The distribution \(F\) is continuous, strictly increasing from zero to one, and differentiable on positive times. Strict increase follows by prescribing a single block that covers the connected graph before its reset and by placing its first Poisson arrival in any chosen nonempty time interval. Such a block has positive probability, since a finite spanning walk may occur before reset. The function \(f\) is continuous and bounded on finite intervals by the exponential expansion. The substitution \(y=F(t)\) and (2) give
\[
I_m=\int_0^1 h(y)(1-y)y^{m-2}\,dy,
\qquad h(y)=\frac{f(F^{-1}(y))}{1-y},\quad \lim_{y\uparrow1}h(y)=r.
\]
The function \(h\) is bounded, including near zero, by the tail limit and continuity. For every \(0<\eta<1\), the integral of \((1-y)y^{m-2}\) from zero to \(1-\eta\), multiplied by \(m^2\), tends to zero. For the full interval the integral is \(1/[m(m-1)]\). Splitting at \(1-\eta\) and taking \(\eta\) small proves \(m^2 I_m\to r\). The right side of (1), after multiplication by \(m^2\), tends to \(1/a<r\). This contradicts (1) for every sufficiently large \(m\).

The proof establishes a finite exceptional range of multiplicities for every fixed component. It does not give a closed threshold uniform in the choice of \(A\).

The exact checker verifies the integral interpretation on repeated edges, three-vertex paths, four-vertex paths and four-cycles, by comparing the rational exponential integral with finishing probabilities from the leaf trace. [Checker](check_da36_many_identical_components.py)
