# GTM176 · Problem 3-11

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

On $\mathfrak o(n)$ (skew-symmetric matrices), $\langle A,B\rangle=\mathop{\mathrm{tr}}(A^TB)=\sum_{i,j}A_{ij}B_{ij}$ is bilinear, symmetric and positive definite. For $\varphi\in O(n)$, $\mathrm{Ad}(\varphi)A=\varphi A\varphi^{-1}=\varphi A\varphi^T$, and

```math
\langle\mathrm{Ad}(\varphi)A,\mathrm{Ad}(\varphi)B\rangle=\mathop{\mathrm{tr}}(\varphi A^T\varphi^T\varphi B\varphi^T)=\mathop{\mathrm{tr}}(\varphi A^TB\varphi^{-1})=\mathop{\mathrm{tr}}(A^TB).
```

So the inner product is $\mathrm{Ad}(O(n))$-invariant, and by Lemma 3.10 and Proposition 3.12 the corresponding left-invariant metric is bi-invariant.

This metric is also given by the same formula at each point: for $A,B\in T_\varphi O(n)\subseteq\mathrm M(n,\mathbb R)$, $\mathop{\mathrm{tr}}\big((\varphi^{-1}A)^T\varphi^{-1}B\big)=\mathop{\mathrm{tr}}(A^TB)$. So it is the metric induced from the Euclidean metric of $\mathrm M(n,\mathbb R)=\mathbb R^{n^2}$. $\blacksquare$
