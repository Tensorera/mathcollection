# Chapter 13 · K.

**Label:** K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L63-L85)

**Status:** Solved

Each maximum exists by compactness. Homogeneity and subadditivity follow pointwise, and a holomorphic function vanishing on the radius-$r$ disc vanishes throughout $D$ by the identity theorem. Thus $M_r$ is a norm.

Put $h(t)=t/(1+t)$ for $t\geq0$. This increasing function satisfies $h(s+t)\leq h(s)+h(t)$, by writing the numerator as $s+t$ and decreasing the two denominators separately. Consequently $d(f,g)=\sum_{n\geq1}2^{-n}h(M_n(f-g))$ is a translation-invariant metric. Its quasinorm is invariant under unimodular scalars and decreases under multiplication by scalars of modulus at most one. Each summand is controlled by the whole sum. Conversely the tail beyond $N$ is at most $2^{-N}$, so controlling finitely many $M_n$ controls the metric. This proves equality of the topologies, continuity of the vector operations and the corresponding equivalence of Cauchy conditions. Every compact subset of $D$ lies in one of the indicated discs, proving the compact convergence assertion.

A Cauchy sequence has uniform limits on all these discs. The limits agree on overlaps and define a holomorphic function by the locally uniform convergence theorem. The preceding metric criterion gives convergence to it, establishing completeness.

Evaluation at zero is continuous, hence $M_0$ is closed and complete. Multiplication by $z$ is a continuous linear bijection from $\mathcal A$ onto $M_0$, since $M_r(zg)\leq rM_r(g)$ and division by $z$ has a removable singularity for functions vanishing at zero. The open mapping theorem gives continuity of its inverse. Directly, the maximum modulus principle applied to $g(z)=f(z)/z$, with $g(0)=f'(0)$, gives $M_r(g)\leq M_r(f)/r$ and hence (3).
