# Theorem 7.15*

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch07-s06-unscrewing-lemma-and-its-applications.tex#L152)

**Label:** Theorem 7.15*

**Status:** Solved

For a coherent $F$ on the complete scheme $X$, write $P_F(m)=\chi(X,F\otimes\bigotimes_{j=1}^s L_j^{m_j})$ for $m\in\mathbb Z^s$. These functions are additive in short exact sequences. We induct on $d=\dim\operatorname{supp}F$, treating the zero sheaf separately. In dimension zero a power of the support ideal kills $F$, so it is a module on a finite Artinian scheme. All line bundles there are trivial and $P_F$ is constant.

For each $i$, the sheaves $F$ and $F\otimes L_i$ are isomorphic on an open containing every generic point of a $d$-dimensional support component. Indeed trivialize on a neighborhood of each such point and remove the other components from that neighborhood. The resulting neighborhoods meet one another only outside the support, where both sheaves are zero. The graph extends to a coherent subsheaf $G_i$ of $F\oplus(F\otimes L_i)$ by taking the kernel of the map to the open direct image of the quotient by the graph. This kernel is coherent by quasi-compactness of the open immersion and Noetherianity. The two projections from $G_i$ have kernels and cokernels supported in dimension at most $d-1$. Additivity now makes the forward difference $\Delta_iP_F(m)=P_F(m+e_i)-P_F(m)$ a signed sum of Euler functions of those smaller sheaves. By induction it is a polynomial of total degree at most $d-1$ for each $i$.

Consequently every mixed forward difference of total order $d+1$ vanishes. On the nonnegative integer lattice, successive univariate Newton expansions give

```math
P_F(m)=\sum_{|a|\le d}(\Delta_1^{a_1}\cdots\Delta_s^{a_s}P_F)(0)\prod_{i=1}^s\binom{m_i}{a_i}.
```

Each term has total degree at most $d$. The same identity holds for negative coordinates by the recurrence $\Delta_i^{d+1}P_F=0$, which determines a preceding value uniquely from the next $d+1$ values. Extend one coordinate at a time. This proves the Snapper polynomial assertion on all of $\mathbb Z^s$.
