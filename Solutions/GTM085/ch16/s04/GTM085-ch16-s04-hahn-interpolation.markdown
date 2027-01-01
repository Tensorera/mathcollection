# 16.4.9(3) (quadrilinear interpolation)

**Label:** 16.4.9(3) (quadrilinear interpolation)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L415)

Order the variables as $(\phi,\psi,f,g)$. The reciprocal exponent vectors in (16.4.24) and (16.4.25) are $(1,0,1/2,1/2)$ and $(1/2,1/2,1,0)$. The multilinear Riesz–Thorin theorem gives the bound with constant one at

$$\left(\frac1p,\frac1q,\frac1r,\frac1s\right)=t(1,0,1/2,1/2)+(1-t)(1/2,1/2,1,0).$$

Hence $1/p=(1+t)/2$, $1/q=(1-t)/2$, $1/r=1-t/2$ and $1/s=t/2$. It follows that $q=p'$, $s=r'$ and $1/r=3/2-1/p$, or $r=2p/(3p-2)$. The desired estimate is $|Q|\leq\|\phi\|_p\|\psi\|_{p'}\|f\|_r\|g\|_{r'}$.

The source has two typographical errors. The fourth argument and its norm at line 417 should use $g$, and the second and third entries on the left at line 421 should be $1/q,1/r$ in that order to match the endpoint estimates.
