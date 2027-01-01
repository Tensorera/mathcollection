# 15.2.3

**Label:** 15.2.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s02-construction-and-examples-of-sidon-sets.tex#L143-L150)

The shortest proof uses 15.2.1. If $E$ is Stechkin, its symmetric closure $E\cup(-E)$ is Stechkin. By 15.2.2 that closure is Sidon, and 15.1.7 gives the result for its subset $E$.

For the indicated direct argument remove zero, partition $E$ into disjoint Rider pieces $E_j$, and choose $b=1/(3tB^2)$ as in 15.2.2. Given signs $u$ on $E$, form on each piece products of $1+2bu(n_k)\cos(n_kx)$. Asymmetry ensures the listed $n_k$ have distinct absolute values, and no reflected singleton $-n_k$ belongs to $E$. Thus on $E$ the singleton coefficients are precisely $bu$ on the given piece and zero on the others. The terms with $s\geq2$ nonconstant factors are indexed by asymmetric signed subsets of $E_j\cup(-E_j)$ and have total magnitude at any frequency at most $\sum_{s\geq2}(Bb)^s\leq b/(2t)$. Nonnegativity bounds the mass by $1+b/(2t)$. Take weak-star limits and sum the measures. Division by $b$ gives uniform error at most $1/2$ on $E$, proving the claim by 15.1.5.
