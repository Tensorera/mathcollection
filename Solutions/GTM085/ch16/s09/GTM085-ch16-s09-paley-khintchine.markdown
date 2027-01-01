# 16.9.3 (Khintchine’s inequality and (16.9.12))

**Label:** 16.9.3 (Khintchine’s inequality and (16.9.12))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s09-absolute-multipliers.tex#L105)

Set $a_j=\varphi(n_j)e^{in_jx_0}$. The lower Khintchine inequality at exponent $1/2$ and orthogonality of the Rademacher functions give

$$\left(\sum_j|a_j|^2\right)^{1/2}=\|h\|_2\leq k_2\|h\|_{1/2}=k_2\left(\int|h|^{1/2}\,d\lambda\right)^2\leq k_2k'.$$

Since the phase factors have modulus one, squaring yields $\sum_{n\in F}|\varphi(n)|^2\leq k_2^2(k')^2$. Line 117 omits the square on $k_2$ if the same constant as in (16.9.11) is intended. Renaming the constant gives the stated uniform boundedness. Taking $F=\{0,\ldots,N\}$ and letting $N\to\infty$ proves the necessity in Paley's theorem.
