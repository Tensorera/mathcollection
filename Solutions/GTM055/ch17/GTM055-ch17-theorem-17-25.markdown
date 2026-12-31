# Chapter 17 · Theorem 17.25.

**Label:** Theorem 17.25.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L1179-L1181)

**Status:** Solved

Theorem 17.24 gives linearity and multiplicativity of $\rho(f)=f(x)$. For the constant function one, use its entire extension and a positively oriented circle $|z|=r>\|x\|$. The uniformly convergent series $R_x(z)=\sum_{n\ge0}x^nz^{-n-1}$ permits termwise integration. Only the coefficient of $z^{-1}$ survives, giving $\rho(1)=1_{\mathcal A}$. Restriction independence gives the same identity on $U$.

For a compact neighborhood $K\subset U$ of the spectrum, choose an envelope $\gamma$ in $K^\circ$ and let $M=\max_{z\in W_\gamma}\|R_x(z)\|$, finite by compactness of the trace. Proposition 17.20 gives

$$\|\rho(f)\|\le\frac{\ell(\gamma)M}{2\pi}\max_{z\in K}|f(z)|.$$

The bound in the printed proof omits the resolvent factor and normalization. Its stated constant $\ell(\gamma)$ need not suffice, as seen for $x=0$ in $\mathbb C$, $f=1$ and a circle of length less than one. The corrected constant proves the theorem. If $f_n\to f$ uniformly on compact subsets, the limit is locally analytic by the scalar Weierstrass theorem and applying this estimate to $f_n-f$ proves norm convergence of the calculus values.
