# Corollary 4.33.1

**Label:** Corollary 4.33.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s10-remarks.tex#L34-L36) · [Kolmogorov conditions](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s09-bernoulli-automorphisms-and-kolmogorov-automorphisms.tex#L76-L86)

With a countable basis, Theorem 4.33 gives countable Lebesgue spectrum and Theorem 2.12 gives strong mixing. The following direct argument removes any need for separability in the corollary.

For $A\in\mathcal K$ and arbitrary measurable $B$, the event $T^{-n}A$ belongs to $T^{-n}\mathcal K$. Thus

```math
|m(T^{-n}A\cap B)-m(A)m(B)|\le\|E(\chi_B\mid T^{-n}\mathcal K)-m(B)\|_1.
```

The decreasing sigma-algebras have trivial tail, so the right side tends to zero by reverse martingale convergence. If $A\in T^r\mathcal K$ for a fixed nonnegative $r$, the same conclusion follows using $n-r$ for large $n$. The union of these increasing algebras generates $\mathcal B$ modulo zero. Approximate any $A$ in measure by $A_0$ from the union. The absolute difference between their two mixing errors is at most $2m(A\triangle A_0)$ uniformly in $n$, by preservation of measure. Taking the upper limit and then arbitrarily close approximations proves strong mixing for all measurable pairs.
