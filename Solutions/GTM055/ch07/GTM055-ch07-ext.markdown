# Chapter 7 · T.

**Label:** T.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L178-L188) · [Theorem 7.12](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L568-L578)

**Status:** Solved

**(i)** Use an everywhere measurable nonnegative representative of $g$, including any exceptional null set in the final exceptional set. The functions $g_N=g\chi_{\{g\le N\}}$ increase to $g$ almost everywhere. By monotone convergence $\int g_N\,d\mu\uparrow\int g\,d\mu<\infty$. Thus $W=\{g>N\}$ has $\int_Wg\,d\mu<\varepsilon$ for large $N$, and $g\le N$ off $W$.

For absolute continuity of the integral, choose $N\ge1$ making the tail integral below $\varepsilon/2$ and put $\delta=\varepsilon/(2N)$. For $\mu(E)<\delta$,

```math
\int_Eg\,d\mu\le\int_Wg\,d\mu+N\mu(E)<\varepsilon.
```

**(ii)** Assume $f_n\to f$ almost everywhere and $|f_n|\le g$ almost everywhere. Outside one null set these conditions hold simultaneously, giving $|f|\le g$ and $|f_n-f|\le2g$. Measurability of the limit up to a null set and domination give integrability of $f$ and all the $f_n$.

First suppose $\mu(X)<\infty$. The null-space case is immediate. Use (i) to choose $\delta$ so that $\mu(E)<\delta$ implies $\int_E2g\,d\mu<\varepsilon/2$. Egorov's theorem on the common full-measure set gives an exceptional measurable $E$ of measure below $\delta$, including the original null set, with uniform convergence on its complement. Eventually $|f_n-f|<\varepsilon/(2\mu(X))$ there. The integral of the error on the complement is at most $\varepsilon/2$, and on $E$ it is below $\varepsilon/2$.

In general choose increasing finite-measure sets $A_k$ covering the support of a measurable representative of $g$ by [Problem J](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L62). Monotone convergence gives $\int_{X\setminus A_k}2g\,d\mu\to0$. Fix $k$ making this below $\varepsilon/2$. Apply the finite-measure proof on $A_k$ to make its integral error below $\varepsilon/2$ for large $n$. This proves convergence in the mean on $X$. The integral triangle inequality gives convergence of the integrals as well.
