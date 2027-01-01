# 16.3.7 (Banach space of bounded partial sums)

**Label:** 16.3.7 (Banach space of bounded partial sums)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L214)

Write $X=L_b^\infty$ and $\|g\|_X=\sup_N\|s_Ng\|_\infty$. The triangle inequality and homogeneity follow from linearity. The Fejér averages of $s_Ng$ are bounded by $\|g\|_X$ and converge to $g$ in $L^1$, proving $\|g\|_\infty\leq\|g\|_X$ by an almost everywhere convergent subsequence. This also proves definiteness.

If $g_j$ is Cauchy in $X$, it converges in $L^\infty$ to a function $g$. For fixed $N$, $s_Ng_j\to s_Ng$ uniformly by convergence of finitely many coefficients. Given $\varepsilon>0$, choose $J$ with $\|g_j-g_k\|_X\leq\varepsilon$ for $j,k\geq J$. Letting $k\to\infty$ for each $N$ yields $\|s_N(g_j-g)\|_\infty\leq\varepsilon$ simultaneously for all $N$. Thus $g\in X$ and $g_j\to g$ in $X$.

Smooth functions belong to $X$ by absolute Fourier convergence. The norm dominates distributional convergence. Translations are isometries since they commute with every $s_N$, and $\|t*g\|_X\leq\|t\|_1\|g\|_X$ follows from $s_N(t*g)=t*s_Ng$. These are all the standing hypotheses. Hence a multiplier $C\to X$ is an m-operator by 16.2.1 and 16.2.7.
