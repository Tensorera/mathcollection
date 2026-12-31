# Chapter III, §1 — Irreducibility of $\lambda_p$

**Label:** Chapter III, §1, verification of irreducibility of λ_p

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch03-abelian-extensions.tex#L64)

**Status:** Solved

For prime $p$, the primitive $p$th roots are all roots of $X^p-1$ except $1$, so $\lambda_p(X)=(X^p-1)/(X-1)$. Translating gives

```math
\lambda_p(X+1)=\frac{(X+1)^p-1}{X}=\sum_{j=1}^p\binom pj X^{j-1}.
```

The leading coefficient is $1$. Every lower coefficient is divisible by $p$ because $p$ is prime, and the constant coefficient is $p$, not divisible by $p^2$. Eisenstein's criterion gives irreducibility over $\mathbb Q$. Translation by $1$ is an automorphism of $\mathbb Q[X]$, so the original polynomial is irreducible too.
