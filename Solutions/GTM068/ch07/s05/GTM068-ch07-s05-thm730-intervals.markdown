# Theorem 7.30(f), open interval approximation

**Label:** Theorem 7.30(f), open interval approximation

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s05-the-spectral-theorem-for-normal-operators.tex#L74) · [Theorem 7.30](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s05-the-spectral-theorem-for-normal-operators.tex#L16)

For a nonempty bounded interval $J$ with endpoints $a,b$, form the open interval $J_n=(a_n,b_n)$ where $a_n=a-1/n$ if $a\in J$ and $a_n=a$ otherwise, and $b_n=b+1/n$ if $b\in J$ and $b_n=b$ otherwise. Leave infinite endpoints unchanged. The same construction covers a singleton by extending both endpoints. Then $J_n\supseteq J$ and $\mathbf1_{J_n}\to\mathbf1_J$ pointwise, including at both endpoints. For the empty interval one may take the empty open set throughout.

Spectral calculus gives $\|(E(J_n)-E(J))x\|^2=\int|\mathbf1_{J_n}-\mathbf1_J|^2\,d\rho_x\to0$ by dominated convergence against the finite scalar measure. The same argument holds for $F$. If $J=J_1\times J_2$, the corresponding product projections converge strongly because

```math
\|E(J_{1,n})F(J_{2,n})x-E(J_1)F(J_2)x\|\le\|(F(J_{2,n})-F(J_2))x\|+\|(E(J_{1,n})-E(J_1))F(J_2)x\|.
```

Both summands tend to zero. In particular the scalar squared norms converge, providing the outer approximation used in the regularity argument.
