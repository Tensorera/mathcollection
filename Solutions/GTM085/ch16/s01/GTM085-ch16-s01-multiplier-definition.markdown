# 16.1.1 (existence and uniqueness of the multiplier operator)

**Label:** 16.1.1 (existence and uniqueness of the multiplier operator)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s01-preliminaries.tex#L26)

For $f\in F$, membership of $\phi$ in $(F,G)$ gives an element $g\in G$ with coefficients $b_n=\phi(n)\widehat f(n)$. If two such elements exist, their difference vanishes on every character and hence on every smooth test function by convergence of its Fourier series in $C^\infty$. This proves uniqueness.

More generally, if $|b_n|\leq C(1+|n|)^k$, the formula $g(\psi)=\sum_n b_n\widehat\psi(-n)$ defines a distribution. Indeed, integration by parts bounds its absolute value by a constant times $\|\psi\|_\infty+\|\psi^{(k+2)}\|_\infty$ for nonnegative integral $k$. Testing on $e_{-n}$ gives $\widehat g(n)=b_n$. This proves the asserted extension of the notation. Linearity follows by applying uniqueness to linear combinations.
