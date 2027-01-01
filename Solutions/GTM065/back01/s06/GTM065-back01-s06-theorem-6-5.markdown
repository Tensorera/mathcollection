# Appendix, Theorem 6.5 — stable moduli and the maximal Toledo boundary

**Label:** Appendix, Theorem 6.5 — stable moduli and the maximal Toledo boundary

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/back01-s06-u-p-q-higgs-bundles-and-hitchin-equations.tex#L52)

The stated sufficiency for stable nonemptiness is false. Suppose $g\ge2$, $p<q$ and $\tau=p(2g-2)$. Write $\mu=(a+b)/(p+q)$, $N=\ker\gamma$, $r=\operatorname{rk}\gamma$, and let $I\subset W$ be the saturation of $(\operatorname{im}\gamma)\otimes K^{-1}$. Semistability applied to $N\oplus0$ and $V\oplus I$ gives
$$
\deg N\le(p-r)\mu,\qquad a+\deg I\le(p+r)\mu
$$
(with equality automatic for a zero or whole test bundle). The generically invertible map $V/N\to I\otimes K$ gives $a-\deg N\le\deg I+r(2g-2)$ by determinants, also true for $r=0$. Hence
$$
\tau=2(a-p\mu)\le r(2g-2)\le\min(p,q)(2g-2).
$$
Interchanging the two sides gives the lower bound. Thus necessity holds for $g\ge2$ without the rank ordering. At the stated positive maximum with $p<q$ we must have $r=p$ and equality throughout. In particular $V\oplus I$ has rank $2p<p+q$ and slope $\mu$, contradicting stability.

For instance $g=2$, $p=1$, $q=2$, $a=1$, $b=-1$ gives $\tau=2$, precisely the allowed upper endpoint. There are polystable examples at these data. Take a degree-one line $L$, put $V=L$, $W=(L\otimes K^{-1})\oplus\mathcal O_X$, let $\gamma$ be the identity into the first twisted summand and let $\beta=0$. In the first two lines the only proper nonzero invariant graded subbundle is the degree $-1$ line, so this pair is stable of slope zero. The remaining line is a slope-zero summand.

**Smoothness also fails for the graded stability of §6.2.** Take $g=2$, $p=q=1$, $a=b=0$. Stability means exactly that both maps are nonzero. Put $L=VW^{-1}$ and let $B,C$ be the zero divisors of $\beta,\gamma$, respectively. They are effective of degree two with $\mathcal O(B)=KL$ and $\mathcal O(C)=KL^{-1}$. These divisors and $L$ vary continuously on the stable moduli space (in families take the relative divisors of the nonzero sections, invariant under change of frames).

Let $\iota$ be the genus-two hyperelliptic involution. Indeed the canonical pencil is base point free by Riemann–Roch and gives a double cover, so $x+\iota x\sim K$ for every $x$. Thus $\iota B\sim 2K-B\sim C$. For $L\ne\mathcal O$, Riemann–Roch gives $h^0(KL^{-1})=1$ since a nontrivial degree-zero line has no section. Consequently $C=\iota B$. The whole space is covered by two closed loci
$$
L=\mathcal O,\qquad C=\iota B.
$$
At a point with $V=W=\mathcal O$ and $\beta=\gamma=\omega$ having distinct zeros $x,\iota x$, neither locus contains a neighborhood. Varying $\gamma$ through nonproportional differentials leaves the second locus. To leave the first, move $x$ to a nearby $y\ne x$, set $B_y=y+\iota x$, $C_y=\iota B_y$, $W=\mathcal O$, $V=\mathcal O(B_y)K^{-1}$. Then $V$ is nontrivial since $B_y$ is not a canonical fibre. Use the divisor sections for the two maps, normalized to limit to $\omega$. This is a holomorphic local family since $B_y+C_y$ is the sum of two canonical fibres, whose defining differentials can be chosen holomorphically locally in the pencil, identifying $\mathcal O(C_y)$ with $KV^{-1}$.

More explicitly, the two loci are closed analytic in the natural moduli structure. Locally the data are $W\in\operatorname{Pic}^0 X$, $(B,C)$ with $B+C\in|2K|$, and a nonzero scalar specifying $\beta\gamma$ in the line of sections with that divisor. These coordinates have a holomorphic inverse by taking $V=W\mathcal O(B)K^{-1}$, the canonical divisor section for $\beta$, and dividing the product by it for $\gamma$. Reciprocal rescalings are precisely the relative line automorphisms. Hence the germ is reducible, impossible for a complex manifold. In fact the $L=\mathcal O$ locus has dimension $2+1+1+1=5$, whereas the other locus has dimension $2+2+1=5$ from $W,B$ and the scalar. Even the predicted dimension here does not give smoothness or a Kähler manifold.

The deformation complex has terms $C^0=\operatorname{End}V\oplus\operatorname{End}W$ and $C^1=(\operatorname{Hom}(W,V)\oplus\operatorname{Hom}(V,W))\otimes K$ with differential $[\Phi,\cdot]$. Riemann–Roch gives $\chi(C^\bullet)=-(p+q)^2(g-1)$. At simple unobstructed points, $h^0=1$ and $h^2=0$ give the claimed dimension $1+(p+q)^2(g-1)$. Indeed the two Euler characteristics are $(p^2+q^2)(1-g)$ and $2pq(g-1)$ since the opposite Hom degrees cancel. The counterexamples disprove the theorem as stated independently of any separate connectedness result. Section 6.1 denotes the irreducible locus by $\mathcal R^*$ and does not define the printed $\mathcal R^s$.
