# §6.7.a, coordinate independence of the Wronski form

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch06-s07-wronski-forms.tex#L14)

**Label:** §6.7.a, coordinate independence of the Wronski form

**Status:** Solved

Write $D_z=d/dz$, $D_\zeta=d/d\zeta$ and $a=dz/d\zeta$, so $D_\zeta=aD_z$. Induction using the product rule gives $D_\zeta^r=a^rD_z^r+\sum_{j<r}c_{rj}D_z^j$. Indeed applying $aD_z$ to the preceding formula differentiates coefficients into lower-order terms, while only its highest derivative produces the new leading derivative. Thus the matrix of successive $\zeta$-derivatives is obtained from the matrix of $z$-derivatives by a lower triangular row transformation with diagonal $1,a,\ldots,a^{l-1}$. The determinant is multiplied by $a^{l(l-1)/2}$. Since $dz=a\,d\zeta$, multiplying by the corresponding tensor power of the coordinate differential makes the two forms identical.
