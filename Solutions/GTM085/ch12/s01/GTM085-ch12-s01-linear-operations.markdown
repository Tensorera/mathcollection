# 12.1.2

**Label:** 12.1.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s01-concerning-c-infty.tex#L51) · [Convergence criterion](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s01-concerning-c-infty.tex#L8-L19)

Fix $p\geq0$. By linearity of differentiation and the triangle inequality,

```math
\|D^p(u_k+v_k-u-v)\|_\infty\leq\|D^p(u_k-u)\|_\infty+\|D^p(v_k-v)\|_\infty\to0.
```

Since a convergent scalar sequence is bounded, $M=\sup_k|\lambda_k|$ is finite. Similarly,

```math
\|D^p(\lambda_ku_k-\lambda u)\|_\infty\leq M\|D^p(u_k-u)\|_\infty+|\lambda_k-\lambda|\|D^pu\|_\infty\to0.
```

Both estimates hold for every derivative order, including zero. Criterion (12.1.1) gives the two claimed convergences in $C^\infty$.
