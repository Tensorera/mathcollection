# §3. Verification that ζ is a chain map

**Label:** §3. Verification that ζ is a chain map

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s03-the-singular-chain-complex-of-a-product-space.tex#L26-L58)

Let $S:I^m\to X$ and $T:I^n\to Y$. Fixing coordinate $i\le m$ in $S\times T$ fixes that coordinate in $S$, while fixing coordinate $m+j$ fixes coordinate $j$ in $T$. Consequently the signed face sum is

```math
\begin{aligned}
\partial(S\times T)&=\sum_{i=1}^m(-1)^i(A_iS-B_iS)\times T\\
&\quad+\sum_{j=1}^n(-1)^{m+j}S\times(A_jT-B_jT)\\
&=(\partial S)\times T+(-1)^mS\times\partial T.
\end{aligned}
```

The right side is $\zeta\partial(S\otimes T)$ for the tensor-product differential. Empty sums cover degree-zero factors. If either factor ignores a coordinate, the product ignores that coordinate in its corresponding block. Thus tensors with a degenerate factor map to degenerate cubes. The identity descends to normalized chains and proves the assertion there as well.
