# Chapter IV, Theorem 2.15 — Algebraicity after specialization

**Label:** Theorem 2.15, algebraicity after specialization

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch04-s02-dimension-of-arbitrary-varieties.tex#L308) · [Statement](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch04-s02-dimension-of-arbitrary-varieties.tex#L304)

**Status:** Solved

The intermediate assertion that the remaining coordinate images must be algebraic over the images of an arbitrary original transcendence basis is false. Let $A=\mathbb C[s,t]$ with generators $x_1=s$, $x_2=st$, $x_3=t$. The first two are algebraically independent, since the monomials $s^i(st)^j=s^{i+j}t^j$ have distinct exponent pairs. They form a transcendence basis and $x_1x_3-x_2=0$. Modulo the nonzero prime $(s)$, however, the first two images are zero and the third image $t$ is transcendental over $\mathbb C$. All coefficients in the relation for $x_3$ have vanished.

The dimension inequality itself has a direct repair. Let $A$ be the finitely generated coordinate domain of the affine irreducible variety and $P\ne0$ the proper prime defining an irreducible proper subvariety. Choose a transcendence basis of $\operatorname{Frac}(A/P)$ from the images of the generators, and lift it to $z_1,\ldots,z_r\in A$. The lifts are algebraically independent because a relation would descend. Moreover $P\cap\mathbb C[z_1,\ldots,z_r]=0$. Choose $0\ne f\in P$. If $f$ were algebraic over $\mathbb C(z_1,\ldots,z_r)$, a minimal relation after clearing denominators would have nonzero constant coefficient, because $f\ne0$ in the fraction field. Reducing modulo $P$ would put that nonzero constant coefficient in $P\cap\mathbb C[z_1,\ldots,z_r]$, a contradiction. Thus $z_1,\ldots,z_r,f$ are algebraically independent. The transcendence degree drops strictly on passing to $A/P$.

Dimension equals transcendence degree for irreducible affine varieties by Theorem 2.14. For a reducible proper subvariety apply the argument to its finitely many components and take their maximum. For a projective irreducible variety use an affine chart meeting the component in question. Its intersection with the ambient irreducible variety cannot be contained in the proper component, since that chart intersection is dense. This proves the stated theorem without the invalid specialization step.
