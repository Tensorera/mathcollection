# Chapter 7 · U.

**Label:** U.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L193-L199) · [Summation of nonnegative functions](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L536-L540)

**Status:** Solved

The integral of $|f-g|$ is independent of the representatives, and it vanishes precisely when $f=g$ almost everywhere. Symmetry and the triangle inequality follow pointwise and by integration. Thus the stated formula gives a metric on the quotient.

Given the Cauchy sequence of classes, choose strictly increasing $n_k$ so that $\int|f_{n_{k+1}}-f_{n_k}|\,d\mu\le2^{-k}$, using successive Cauchy thresholds. On a common full-measure set take measurable representatives and define

```math
H=|f_{n_1}|+\sum_{k=1}^{\infty}|f_{n_{k+1}}-f_{n_k}|.
```

Monotone convergence gives $\int H\,d\mu\le\int|f_{n_1}|\,d\mu+\sum_k2^{-k}<\infty$. Hence $H$ is finite almost everywhere. On that full-measure set the series of successive differences converges absolutely in $\mathbb C$. Its telescoping partial sums give a limit $f$ of the selected subsequence, and $|f_{n_k}|\le H$ for every $k$. Redefine $H$ and $f$ as zero on the exceptional null set if necessary. This gives the requested single integrable majorant $\varphi=H$, as well as an integrable measurable limit since $|f|\le H$.

For each $k$ the tail estimate gives

```math
\int|f-f_{n_k}|\,d\mu\le\sum_{j\ge k}\int|f_{n_{j+1}}-f_{n_j}|\,d\mu\le\sum_{j\ge k}2^{-j}\longrightarrow0.
```

Thus the subsequence of classes converges to $[f]$. A Cauchy sequence in a metric space with a convergent subsequence converges to its subsequence's limit by the triangle inequality. Therefore the full sequence converges to $[f]$, proving completeness.
