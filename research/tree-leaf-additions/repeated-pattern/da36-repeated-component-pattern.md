# Repeating a fixed pattern of added components changes a star’s finishing matrix

Take a fixed nonempty list of connected graphs \(A_1,\ldots,A_s\), each with at least two vertices. For each \(m\ge2\), add edges to a star so that its leaf graph contains \(m\) copies of every component in the list. The augmented star has a different finishing matrix for all sufficiently large \(m\). The same conclusion holds for a fixed list containing singleton components and at least one nonsingleton component, by the untouched-leaf result. [Repeated identical components](da36-many-identical-components.md) · [Sibling additions](../da36-sibling-additions.md)

Write \(a_i=|V(A_i)|\) and \(M=\sum_i a_i\), so there are \(mM\) leaves. After common rescaling of the Poisson time, the blocks of one copy of \(A_i\) arrive at rate \(a_i\), independently for all copies. Let \(F_i(t)\) be the completion distribution and \(f_i(t)=F_i'(t)\). The same inclusion–exclusion argument as for identical components gives
\[
1-F_i(t)\sim d_i e^{-r_i t},\qquad f_i(t)\sim r_i d_i e^{-r_i t},
\]
where \(r_i=a_i\min_v\Pr(\text{a uniform block visits }v)>1\) and \(d_i\) counts the singleton minimizers.

Fix \(i\) with \(r_i=r:=\min_{j}r_j\). Let \(K(t)=\prod_{j=1}^sF_j(t)\), the distribution of the maximum completion time in one copy of the fixed list, and \(d=\sum_{j:r_j=r}d_j\). Then
\[
1-K(t)\sim d e^{-rt},\qquad K'(t)\sim rd e^{-rt}.
\]
The probability that the last completed component is a copy of type \(i\) from a uniform reset start equals
\[
m\int_0^\infty f_i(t)\prod_{j\ne i}F_j(t)K(t)^{m-1}\,dt.
\]
With \(y=K(t)\), the prefactor relative to \(K'(t)\) in this integral tends to \(d_i/d\) as \(y\) tends to one. The prefactor is between zero and one because \(K'\) is the sum of these nonnegative prefactors before division. The density \(m y^{m-1}\) concentrates at one, so the probability tends to \(d_i/d\). For a type with \(r_j>r\) the same argument gives a limit of zero. Uniform finishing requires type \(j\) to finish with probability \(a_j/M>0\), independent of \(m\). Thus if any \(r_j\ne r\) the matrix differs for all sufficiently large \(m\).

It remains to consider \(r_1=\cdots=r_s=r\). The reset-start probabilities just computed converge to \(d_j/d\), where now \(d=\sum_jd_j\). If any of these limits differs from \(a_j/M\), uniformity again fails for all sufficiently large \(m\). Assume \(d_j/d=a_j/M\) for all \(j\).

Starting from a uniform leaf of a fixed copy of \(A_i\) preapplies one block to that copy, replacing its completion distribution by \(F_i+f_i/a_i\). For a second copy of the same type \(i\), the resulting increase of its last-component probability is
\[
\frac1{a_i}\int_0^\infty f_i(t)^2
       \prod_{j\ne i}F_j(t)^2 K(t)^{m-2}\,dt.
\]
The identity follows by counting the \(m-2\) unaffected copies of type \(i\) and all \(m\) copies of other types. Under uniform finishing the increase must be
\[
\frac{a_i}{mM-1}-\frac{a_i}{mM}
   =\frac{a_i}{mM(mM-1)}.
\]
Upon substituting \(y=K(t)\), the first integral with its factor \(1/a_i\) equals \(\int_0^1 h(y)(1-y)y^{m-2}\,dy\), where
\[
h(K(t))=\frac{f_i(t)^2\prod_{j\ne i}F_j(t)^2}
                    {a_iK'(t)(1-K(t))}.
\]
The tail equivalents give \(h(y)\to (r/a_i)(d_i/d)^2=r a_i/M^2\) as \(y\uparrow1\). This is enough to take the limit after multiplying by \(m^2\). For any \(\eta>0\), the contribution of \(y\le1-\eta\) is exponentially small, since in the time integral the corresponding compact interval has a bounded integrand before the factor \(K(t)^{m-2}\). The tail contribution has limiting mass one against \(m^2(1-y)y^{m-2}\). Uniform finishing would instead make this limit \(a_i/M^2\), a contradiction because \(r>1\).

The original notes and code are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
