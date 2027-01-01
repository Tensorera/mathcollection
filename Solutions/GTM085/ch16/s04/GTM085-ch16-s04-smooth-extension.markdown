# 16.4 (extension of (16.4.2) from smooth inputs)

**Label:** 16.4 (extension of (16.4.2) from smooth inputs)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L21)

Suppose $p<\infty$ and $\|A*t\|_q\leq C\|t\|_p$ for every smooth $t$. For $f\in L^p$, choose smooth $t_j\to f$ in $L^p$. The estimate on differences makes $A*t_j$ Cauchy in the Banach space $L^q$, including $q=\infty$. Let its limit be $g$.

Since norm convergence implies convergence of Fourier coefficients on the circle, $\widehat g(n)=\lim_j\widehat A(n)\widehat t_j(n)=\widehat A(n)\widehat f(n)$. Thus $g=A*f$ distributionally. Passing to the norm limit gives $\|A*f\|_q\leq C\|f\|_p$. Uniqueness of the extension follows from density. This argument also proves that testing smooth functions gives the optimal constant.
