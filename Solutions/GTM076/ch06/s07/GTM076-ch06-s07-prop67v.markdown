# Proposition 6.7 (v)

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch06-s07-wronski-forms.tex#L32)

**Label:** Proposition 6.7 (v)

**Status:** Solved

Let $D=d/dz$. The row indexed by $r$ of the Wronskian matrix of the products has entries $D^r(\psi\varphi_j)=\sum_{s=0}^r\binom rs D^{r-s}(\psi)D^s(\varphi_j)$ by the iterated product rule. Consequently the new matrix is the original one multiplied on the left by the lower triangular matrix with entries $\binom rs D^{r-s}(\psi)$ for $s\le r$. Each diagonal entry equals $\psi$, so its determinant is $\psi^l$. Taking determinants and multiplying by the unchanged tensor power of $dz$ proves $W(\psi\varphi_1,\ldots,\psi\varphi_l)=\psi^lW(\varphi_1,\ldots,\varphi_l)$. No division by $\psi$ is involved, so this holds also at its zeros.
