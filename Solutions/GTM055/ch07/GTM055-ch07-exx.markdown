# Chapter 7 · X.

**Label:** X.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L219-L225) · [Theorem 7.12](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L568-L578)

**Status:** Solved

For fixed $\varepsilon>0$ let $E_n=\{|f_n-f|\ge\varepsilon\}$ and $H_N=\bigcup_{n\ge N}E_n$. Almost-everywhere convergence makes $\bigcap_N H_N$ null. If $\mu(X)<\infty$, continuity from above gives $\mu(H_N)\to0$. Since $E_N\subseteq H_N$, convergence in measure follows.

If $f_n\to f$ in the mean, the pointwise inequality $\varepsilon\chi_{E_n}\le|f_n-f|$ gives $\mu(E_n)\le\varepsilon^{-1}\int|f_n-f|\,d\mu\to0$, without a finite-measure assumption.

Conversely assume convergence in measure. Choose strictly increasing $n_k$ with $\mu(A_k)\le2^{-k}$ for $A_k=\{|f_{n_k}-f|\ge1/k\}$. For every $N$,

```math
\mu\left(\bigcap_m\bigcup_{k\ge m}A_k\right)\le\mu\left(\bigcup_{k\ge N}A_k\right)\le\sum_{k\ge N}2^{-k}.
```

Letting $N$ tend to infinity shows that only a null set belongs to infinitely many $A_k$. At every other point the subsequence eventually has error below $1/k$, proving almost-everywhere convergence.

Finally suppose $|f_n|\le g$ almost everywhere with $g$ integrable and $f_n\to f$ in measure. The almost-everywhere convergent subsequence just obtained shows $|f|\le g$ almost everywhere, hence integrability of the measurable limit. Every subsequence still converges in measure and therefore has a further subsequence converging almost everywhere to $f$. On this further subsequence ordinary dominated convergence gives convergence in mean to $f$. If the original mean errors did not tend to zero, some subsequence would have all its errors bounded below by a fixed positive number, contradicting the further-subsequence conclusion. Thus $\int|f_n-f|\,d\mu\to0$, and the integral triangle inequality gives $\int f_n\,d\mu\to\int f\,d\mu$, as required.
