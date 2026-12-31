# Chapter II, Example 2.22 — Irreducibility after homogenization

**Label:** Example 2.22, irreducibility

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch02-s02-affine-and-projective-varieties-examples.tex#L370)

**Status:** Solved

The monic quadratic $f=Y^2-X^2(X-1)$ cannot factor over $\mathbb R[X]$ into monic linear factors in $Y$, since $X^2(X-1)$ has odd order at $X=1$ and cannot be a square. A nonunit factor independent of $Y$ is excluded by the leading coefficient one. Thus $f$ is irreducible.

Its homogenization $F=Y^2Z-X^3+X^2Z$ is not divisible by $Z$. In a factorization $F=AB$ the factors must be homogeneous, since the smallest and largest nonzero homogeneous degrees add under multiplication in a domain and coincide for $F$. Setting $Z=1$ factors $f$, so one factor, say $A$, becomes a nonzero constant. Homogeneity forces $A=cZ^{\deg A}$, and $Z\nmid F$ forces $\deg A=0$. This proves irreducibility. Homogenizing $Y^2Z-(1-Z)$ in $X$ gives this same $F$.
