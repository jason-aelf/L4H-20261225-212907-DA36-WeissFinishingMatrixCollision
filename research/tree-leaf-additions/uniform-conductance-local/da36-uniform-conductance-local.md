# Local rigidity of the uniform finishing matrix for reversible conductances

Let \(n\ge3\). Give each edge of the complete graph a positive symmetric conductance \(c_{xy}=c_{yx}\), and at \(x\) let the random walk choose a neighbor in proportion to its conductance. In a neighborhood of the conductance vector \(c_{xy}=1\), the only vectors with uniform off-diagonal finishing matrix are those with all conductances equal. This is a local theorem in the open cone of positive conductances. [Weiss’s finishing question](https://mathoverflow.net/q/519774)

Lovász and Winkler consider unweighted undirected simple graphs. Buchanan, Horn, and Rombach extend that classification to unweighted directed graphs. Their first-step obstruction requires an absent transition, whereas the present weighted graph has complete support. Reversibility gives the familiar identity \(LP=P^\mathsf TL\) for its conductance Laplacian; this identity alone is automatic for a uniform finishing matrix \(P=(J-I)/(n-1)\). [Lovász–Winkler](https://doi.org/10.1002/jgt.3190170505) · [Buchanan–Horn–Rombach](https://doi.org/10.47443/dml.2022.158)

## Finishing derivative from Dirichlet systems

Let \(w_{xy}=w_{yx}\), \(w_{xx}=0\), be a perturbation direction and take \(c_{xy}=1+\epsilon w_{xy}\). Fix distinct vertices \(x,y\). For a set \(U\) containing \(y\) and excluding \(x\), put \(s=|U|\), \(S=V\setminus U\), and let \(h_U(u)\) denote the probability of first hitting \(U\) at \(y\). The finishing probability is the sum of \((-1)^{s-1}h_U(x)\) over all such \(U\). This is inclusion–exclusion for the requirement that every vertex distinct from \(y\) be seen before \(y\). Terms containing \(x\) are zero. It is also the time-integrated finite reversible-chain identity of Ohwa and Shirai. [Ohwa–Shirai, Theorem 1](https://doi.org/10.2206/kyushujm.62.281) At unit conductance \(h_U=1/s\) on \(S\), and its fixed boundary values are one at \(y\) and zero at the other members of \(U\). Differentiating the first-step system gives
\[
\dot h_U(x)=\frac1n\left(A_U(x)+\frac1s\sum_{u\in S}A_U(u)\right),
\qquad A_U(u)=w_{uy}-\frac1s\sum_{v\in U}w_{uv}.
\tag{1}
\]
Indeed the interior Laplacian at unit conductance is \(nI-J_S\), whose inverse is \(n^{-1}(I+s^{-1}J_S)\). Each of the finitely many Dirichlet inverses is smooth near unit conductance, so these derivatives determine the derivative of the finishing matrix.

The finishing matrix is invariant under common scaling. After subtracting the common edge mean from a perturbation, it has a unique decomposition
\[
w_{xy}=a_x+a_y+b_{xy}\quad(x\ne y),\qquad \sum_xa_x=0,\qquad \sum_{y\ne x}b_{xy}=0.
\]
Indeed choose \(a_x=(n-2)^{-1}\sum_{y\ne x}w_{xy}\) for a mean-zero \(w\), and define \(b\) by subtraction.

## Vertex perturbations

Write \(H_{n-1}=\sum_{j=1}^{n-1}j^{-1}\). For \(w_{uv}=a_u+a_v\), the right-hand contribution \(A_U(u)=a_y-s^{-1}\sum_{v\in U}a_v\) is independent of \(u\in S\). In (1), this gives \(\dot h_U(x)=A_U(x)/s\). At each size \(s\), average over \(U\) containing \(y\) and excluding \(x\). Each vertex other than \(x,y\) lies in \(U\) with probability \((s-1)/(n-2)\), so
\[
\mathbb E[\dot h_U(x)]
=\frac{s-1}{(n-2)s^2}\bigl((n-1)a_y+a_x\bigr).
\]
Summing over set sizes and using
\[
\sum_{s=1}^{n-1}(-1)^{s-1}\binom{n-2}{s-1}\frac{s-1}{s^2}
=\frac{1-H_{n-1}}{n-1}
\tag{2}
\]
gives
\[
DP[a]_{xy}=\frac{1-H_{n-1}}{(n-1)(n-2)}\bigl((n-1)a_y+a_x\bigr).
\tag{3}
\]
For (2), the binomial sums with summands \(1/s\) and \(1/s^2\) are the integrals of \((1-z)^{n-2}\) and \(-\log z\,(1-z)^{n-2}\) over \([0,1]\). Their values are \(1/(n-1)\) and \(H_{n-1}/(n-1)\), respectively. The second value follows by integration by parts using the primitive \((1-(1-z)^{n-1})/(n-1)\) and expanding \((1-(1-z)^{n-1})/z=\sum_{j=0}^{n-2}(1-z)^j\).

## Zero-row-sum perturbations

Now let \(w=b\) have zero row sums and \(n\ge4\); for \(n=3\) every such \(b\) is zero. Write \(N=n-2\) and \(E=b_{xy}\). The sum of the weights from \(x\) into the \(N\) unmarked vertices is \(-E\), as is the corresponding sum from \(y\). The sum over unordered edges among the unmarked vertices is \(E\). This follows by summing the zero rows at the unmarked vertices. In (1), \(\sum_{u\in S}A_U(u)=\sum_{u\in S}b_{uy}-s^{-1}\sum_{u\in S,v\in U}b_{uv}\). Thus this expression, after averaging over \(U\) of a fixed size \(s\), depends only on \(E\), by the four classes of edges just described. Put \(t=s-1\) and \(q=n-s-1=N-t\). Explicitly,
\[
\mathbb E[A_U(x)]=\frac{(n-1)t}{Ns}E,
\quad
\mathbb E\!\sum_{u\in S}b_{uy}=\frac{t}{N}E,
\quad
\mathbb E\!\sum_{u\in S,v\in U}b_{uv}
=\frac{2tq}{N(N-1)}E .
\]
The crossing sum formula counts the edge \(xy\), the edges from \(x\) to the \(t\) unmarked vertices of \(U\), the edges from \(y\) to the \(q\) unmarked vertices in \(S\), and the unmarked crossing edges. The first three expected weights sum to zero, leaving the indicated sampling probability on the last class. Substitution gives
\[
\mathbb E[\dot h_U(x)]
=\frac{(s-1)((n-2)s-2)}{n(n-2)(n-3)s^2}(n-1)E.
\]
Summing with the inclusion–exclusion signs yields
\[
DP[b]_{xy}=\frac{2H_{n-1}-n}{n(n-2)(n-3)}\,b_{xy}.
\tag{4}
\]
In detail, expand \((s-1)((n-2)s-2)/s^2\) as \((n-2)-n/s+2/s^2\). The constant term has zero alternating binomial sum, and the two other sums were evaluated in (2).

## Isolation and the leaf addition consequence

The antisymmetric part of (3) vanishes exactly when all \(a_x\) are equal, since its coefficient is nonzero and \(n>2\). The zero-sum normalization then gives \(a=0\). The term (4) is symmetric and its coefficient is nonzero: \(H_{n-1}<n/2\) for \(n\ge4\), by checking \(n=4\) and noting that each increment of \(H_{n-1}\) is less than \(1/2\). Therefore the derivative is injective on the space of mean-zero edge weights.

Normalize the edge mean to one. An injective linear map between finite-dimensional spaces has a positive lower norm bound on the unit sphere. The differentiability remainder is little-oh of the norm of the perturbation, so the finishing matrix differs from the uniform matrix for every sufficiently small nonzero normalized perturbation. This proves local rigidity.

An unweighted star's leaf trace has equal conductance \(1/n\) on every pair of distinct leaves. Adding sufficiently small positive weights along any fixed nonconstant pattern of pairs therefore changes its finishing matrix, after normalizing the trace conductances. This consequence concerns weak weighted additions. The unweighted problem imposes a fixed addition of one unit per chosen pair, outside the conclusion of local rigidity.

For a fixed nonconstant pattern \(w\), there can be only finitely many positive strengths \(\epsilon\) at which \(1+\epsilon w\) is positive and has uniform finishing. Each entry of the finishing matrix is a rational function of \(\epsilon\), by the finite Dirichlet systems. At least one entry differs to first order at zero. Its nonzero numerator has only finitely many roots.
