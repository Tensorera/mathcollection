# Chapter 19 · Proposition 19.2 (Cauchy Criterion for Infinite Series).

**Label:** Proposition 19.2 (Cauchy Criterion for Infinite Series).

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L252)

**Status:** Solved

Let $s_N=\sum_{n=0}^Nx_n$. If $s_N$ converges, it is Cauchy. Given $\varepsilon>0$, choose $K$ so large that all $s_m,s_n$ with indices at least $K-1$ differ by less than $\varepsilon$. Then $\|\sum_{n=K}^{K+p}x_n\|=\|s_{K+p}-s_{K-1}\|<\varepsilon$ for every positive integer $p$.

Conversely use the printed condition with $\varepsilon/2$. Every $s_m$ with $m\ge K+1$ then lies within $\varepsilon/2$ of $s_{K-1}$. Hence any two such partial sums differ by less than $\varepsilon$. They form a Cauchy sequence and completeness gives convergence. This also explains why the formulation with one fixed starting index and strictly positive $p$ suffices.

For a series starting at one the same reasoning applies. For a bilateral primary sum impose the criterion separately on $(x_{-n})_{n\ge1}$ and $(x_n)_{n\ge0}$. For a principal value impose it on the one-sided sequence $y_0=x_0$, $y_n=x_n+x_{-n}$ for $n\ge1$, whose partial sums are exactly the symmetric partial sums.
