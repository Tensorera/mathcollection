# Theorem 2.1 (Weierstrass formula), estimates

**Label:** Theorem 2.1 (Weierstrass formula), estimates

[Source](../../../../ConvertedLatex%28EN%29/GTM038/chapters/ch03-s02-the-weierstrass-formula.tex#L50) · [Printed estimate](../../../../ConvertedLatex%28EN%29/GTM038/chapters/ch03-s02-the-weierstrass-formula.tex#L13)

**Status:** Solved

The printed quotient estimate has $t_1^{-1}$ where the construction gives $t_1^{-s}$. In fact the printed claim is false. Take one variable, $s=2$, $t_1=1/4$, $g=f=z_1^2$ and $\varepsilon=1/2$. The error in the hypothesis is zero. Division gives $q=1,r=0$, so the printed bound would say $1\le1/2$.

For the corrected estimate the disjoint coefficient ranges give $t_1^s\|q_\lambda\|+\|r_\lambda\|=\|f_\lambda\|$. Consequently $\|f_{\lambda+1}\|\le\varepsilon\|f_\lambda\|$ and induction gives $\|f_\lambda\|\le\varepsilon^\lambda\|f\|$. Summing and using $g_sq=\sum q_\lambda$ yields

```math
\|g_sq\|\le\frac{t_1^{-s}\|f\|}{1-\varepsilon},\qquad \|r\|\le\frac{\|f\|}{1-\varepsilon}.
```

These include $s=0$ with empty remainder. Non-strict inequalities also cover vanishing iterates.
