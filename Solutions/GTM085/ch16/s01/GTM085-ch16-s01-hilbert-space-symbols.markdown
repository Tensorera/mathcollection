# 16.1.2(4)

**Label:** 16.1.2(4)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s01-preliminaries.tex#L38)

Plancherel identifies $U_\phi$ with coordinate multiplication on $\ell^2$. A bounded symbol gives $\|U_\phi f\|_2\leq\|\phi\|_\infty\|f\|_2$, and testing on $e_n$ proves equality of the operator norm and the symbol norm. If $\phi$ is unbounded, choose distinct $n_j$ with $|\phi(n_j)|\geq j$. The sequence equal to $1/j$ there and zero elsewhere belongs to $\ell^2$, while its product with $\phi$ does not. Riesz–Fischer supplies the corresponding counterexample in $L^2$.

The bounded sequence $\phi$ defines the unique pseudomeasure $A$ by $A(\psi)=\sum_n\phi(n)\widehat\psi(-n)$. The Fourier coefficients of $A*f$ are exactly $\phi\widehat f$, proving (16.1.2). Translation multiplies these coefficients by $e^{-ina}$, which commutes with $\phi(n)$. This proves translation invariance as well as the asserted continuity.
