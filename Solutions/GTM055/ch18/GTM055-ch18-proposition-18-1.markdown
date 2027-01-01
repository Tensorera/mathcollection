# Chapter 18 · Proposition 18.1.

**Label:** Proposition 18.1.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L347-L373)

**Status:** Solved

The total variation of a finite complex measure is finite. The partition formula gives $|c\xi|(X)=|c||\xi|(X)$ and $|\xi+\zeta|(X)\le|\xi|(X)+|\zeta|(X)$. Since $|\xi(E)|\le|\xi|(X)$ for every Borel $E$, zero norm forces the zero measure. These facts prove the norm axioms.

Let $(\xi_n)$ be variation-norm Cauchy. For each $E$, the scalars $\xi_n(E)$ are Cauchy and define a finitely additive limit $\xi(E)$. Given $\varepsilon>0$, choose $N$ so that $\|\xi_n-\xi_m\|<\varepsilon$ for $n,m\ge N$. Letting $m\to\infty$ gives $|\xi_n(E)-\xi(E)|\le\varepsilon$ simultaneously for all $E$ and $n\ge N$. Thus convergence is uniform on Borel sets. If $E_k\uparrow E$, then $|\xi(E)-\xi(E_k)|\le2\varepsilon+|\xi_N(E)-\xi_N(E_k)|$. Taking the upper limit and then decreasing $\varepsilon$ to zero gives continuity from below, hence countable additivity by applying this to partial disjoint unions.

For any finite Borel partition $(A_j)$ and $n\ge N$, we have $\sum_j|\xi_n(A_j)-\xi(A_j)|=\lim_m\sum_j|\xi_n(A_j)-\xi_m(A_j)|\le\varepsilon$. Taking the supremum gives $\|\xi_n-\xi\|\le\varepsilon$. In particular the limit has finite variation and the space is complete.
