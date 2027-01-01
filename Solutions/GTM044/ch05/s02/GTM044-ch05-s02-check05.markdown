# Chapter V, Theorem 2.26 — Substitution of the formal expansion

**Label:** Theorem 2.26, substitution into the algebraic equation

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch05-s02-valuation-rings.tex#L260) · [Theorem 2.26](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch05-s02-valuation-rings.tex#L242)

**Status:** Solved

Let $T$ have order one, let $x\in R$, and put $s_n=\sum_{i=0}^nc_iT^i$. The recursive construction gives $s_n-x\in\mathfrak m^{n+1}$. Clear denominators in the algebraic relation to obtain a nonzero $p(T,Z)=\sum_{j=0}^d a_j(T)Z^j\in\mathbb C[T,Z]$ with $p(T,x)=0$. Then

```math
p(T,s_n)-p(T,x)=(s_n-x)\sum_{j=1}^d a_j(T)\sum_{k=0}^{j-1}s_n^{j-1-k}x^k.
```

The second factor belongs to $R$. Consequently $p(T,s_n)\in\mathfrak m^{n+1}$, which proves the requested estimate for every prescribed power of $\mathfrak m$. If one keeps the rational-function coefficients of the minimal polynomial, the bound changes by only a fixed denominator order.

Let $S(T)=\sum_{i\ge0}c_iT^i$. For any $N$ and $n\ge N$, the polynomial and formal substitutions agree modulo $T^N$. Since $T$ has order one and nonzero complex constants have order zero, the valuation of a nonzero polynomial in $T$ equals its lowest exponent. Hence $p(T,s_n)$ has zero coefficients in degrees below $N$. It follows that $p(T,S(T))=0$ in $\mathbb C[[T]]$. This justifies the formal substitution without assuming analytic convergence in advance.
