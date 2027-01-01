# Equation (1.1) — Fourier transform and derivative norms

**Label:** Equation (1.1) — Fourier transform and derivative norms

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s01-sobolev-spaces.tex#L47) · [Normalization](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s01-sobolev-spaces.tex#L61)

For $f\in C_c^\infty(\mathbf R^n)$, integration by parts gives $\widehat{\partial_jf}(y)=iy_j\hat f(y)$. Hence with $D^\alpha=(-i)^{|\alpha|}\partial^\alpha$ one has $\widehat{D^\alpha f}=y^\alpha\hat f$. For a nonnegative integer $s$, expansion of $(1+\sum_j y_j^2)^s$ gives a finite sum of all monomials $y^{2\alpha}$ with $|\alpha|\le s$ and strictly positive coefficients. It is therefore bounded above and below by positive constants times $\sum_{|\alpha|\le s}|y^\alpha|^2$.

With the source's Fourier factor $(2\pi)^{-n}$ and ordinary Lebesgue measure, Plancherel gives $\int|\hat f|^2=(2\pi)^{-n}\int|f|^2$. Applying it to each derivative proves the claimed equivalence between the Fourier Sobolev norm and the square root of the sum of squared derivative norms. The literal equality of ordinary $L^2$ norms at line 61 fails for nonzero $f$ in positive dimension under this normalization. It would hold with unitary Fourier normalization $(2\pi)^{-n/2}$ or a corresponding measure adjustment. The norm equivalence survives the fixed constant.

More precisely, writing $\alpha!=\prod_j\alpha_j!$, we obtain
$$
\|f\|_{s,\mathbf R^n}^2=(2\pi)^{-n}
\sum_{|\alpha|\le s}\frac{s!}{(s-|\alpha|)!\alpha!}\|D^\alpha f\|_{L^2}^2.
$$
Even if both zero norms at line 61 denote (1.1), each is the corresponding ordinary norm times $(2\pi)^{-n/2}$, so their ratio is unchanged. For any real $s$ the integral in (1.1) is finite on test functions by rapid decay and defines a norm by injectivity and weighted $L^2$.

For integral $s\ge0$ the identity extends to $L^2$ functions with weak derivatives through order $s$ in $L^2$, since the multiplier identity holds in tempered distributions. Conversely, finite weighted Fourier norm forces every $y^\alpha\hat f$ in the sum into $L^2$, giving those weak derivatives by inversion. These functions belong to the indicated completion. Indeed, multiply by $\chi(x/R)$ with $\chi$ smooth, compactly supported and one near zero. In each derivative the undifferentiated cutoff term converges in $L^2$ by dominated convergence and each other term is bounded in $L^2$ by $O(R^{-1})$ times a lower derivative norm. Mollifying each truncated function approximates all finitely many derivatives in $L^2$ simultaneously.
