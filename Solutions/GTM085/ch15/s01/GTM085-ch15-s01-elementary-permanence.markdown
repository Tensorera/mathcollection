# 15.1.7

**Label:** 15.1.7

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s01-introduction-of-sidon-sets.tex#L313)

If $D\subset E$, every $D$-spectral polynomial is $E$-spectral, so $B_D\leq B_E$. For finite $F$ and $g\in\mathbf T_{E\cup F}$ remove $h=\sum_{n\in F\setminus E}\widehat g(n)e_n$. With $m=|F\setminus E|$ the coefficient bound gives $\|h\|_\infty\leq\|\widehat h\|_1\leq m\|g\|_\infty$. Since $g-h$ is $E$-spectral,

```math
\|\widehat g\|_1\leq B_E\|g-h\|_\infty+\|\widehat h\|_1\leq[B_E(1+m)+m]\|g\|_\infty.
```

Thus finite additions preserve the property. Multiplication by $e_n$ carries $\mathbf T_E$ bijectively onto $\mathbf T_{n+E}$, preserving the uniform norm and translating coefficients without altering their absolute sum. Likewise $g(x)\mapsto g(-x)$ carries $\mathbf T_E$ onto $\mathbf T_{-E}$ and preserves both norms. Consequently $B_{n+E}=B_E=B_{-E}$.
