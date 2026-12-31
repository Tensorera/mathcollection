# Chapter 7 · Proposition 7.4.

**Label:** Proposition 7.4.

[Omitted proof](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L325-L337)

**Status:** Solved

For measurable $E_n$ disjointize them by $D_1=E_1$ and $D_n=E_n\setminus\bigcup_{j<n}E_j$ for $n>1$. The $D_n$ are measurable, pairwise disjoint, and have the same union as the $E_n$. By countable additivity and monotonicity,

```math
\mu\left(\bigcup_nE_n\right)=\sum_n\mu(D_n)\le\sum_n\mu(E_n).
```

If the $E_n$ increase, these differences are $D_n=E_n\setminus E_{n-1}$ for $n>1$. Their first $N$ terms have disjoint union $E_N$, so $\mu(E_N)=\sum_{n\le N}\mu(D_n)$. Letting $N$ increase proves continuity from below, even when the limit is infinite.

Conversely let $v$ be a finitely additive nonnegative measure and take pairwise disjoint $E_n$ with union $E$. The finite partial unions $F_N$ satisfy $v(F_N)=\sum_{n\le N}v(E_n)\le v(E)$ by monotonicity. Thus $\sum_n v(E_n)\le v(E)$. Countable subadditivity gives the reverse inequality if assumed. Alternatively, continuity from below applied to $F_N\uparrow E$ gives $v(E)=\lim_Nv(F_N)=\sum_n v(E_n)$ directly. Either hypothesis proves countable additivity.
