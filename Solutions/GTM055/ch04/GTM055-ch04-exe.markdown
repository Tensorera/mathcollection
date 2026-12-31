# Chapter 4 · E.

**Label:** E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L91-L97)

**Status:** Solved

If $x_n$ is Cauchy and $x_{k_j}\to x_0$, choose $N$ so that any two terms beyond $N$ are within $\varepsilon/2$. Choose $j$ with $k_j\ge N$ and $\rho(x_{k_j},x_0)<\varepsilon/2$. The triangle inequality then gives $\rho(x_n,x_0)<\varepsilon$ for every $n\ge N$.

For each $n$ let $N_n$ be a Cauchy threshold for $2^{-n}$. Recursively choose $k_n\ge N_n$ strictly increasing. Then $y_n=x_{k_n}$ satisfies $\rho(y_n,y_{n+1})<2^{-n}$, so the sum of successive distances is finite. Conversely whenever that sum is finite, for $m>n$ we have

```math
\rho(y_n,y_m)\le\sum_{j=n}^{m-1}\rho(y_j,y_{j+1})\le\sum_{j=n}^{\infty}\rho(y_j,y_{j+1})\longrightarrow0.
```

Thus such a sequence is Cauchy. If every sequence with finite sum of successive distances converges, the constructed subsequence of each Cauchy sequence converges. The first paragraph then gives convergence of the entire sequence, proving completeness.
