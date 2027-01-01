# 7.6 — Hopf algebra formulas (unnumbered reader check)

**Label:** 7.6 (unnumbered reader check)

[Source](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch07-s06-hopf-algebras.tex#L29)

**Status:** Solved

For a regular function $f$, the three pullbacks are $e^*f=f(e)$, $(\mu^*f)(x,y)=f(xy)$ and $(i^*f)(x)=f(x^{-1})$, where the operations are those of the group. On $\mathbf G_a$ these give $0$, $T\otimes1+1\otimes T$ and $-T$ for $f=T$. On $\mathbf G_m$ they give $1$, $T\otimes T$ and $T^{-1}$. The values on $T^{-1}$ are the reciprocals of the latter three expressions.

For $\mathrm{GL}_n$, evaluating the entry function $T_{ij}$ at the identity gives $\delta_{ij}$. Matrix multiplication gives $\mu^*(T_{ij})=\sum_hT_{ih}\otimes T_{hj}$. The adjugate formula gives $i^*(T_{ij})=(-1)^{i+j}d^{-1}\det(T_{rs})_{r\ne j,s\ne i}$ because the inverse uses the transposed cofactor matrix. Finally multiplicativity of the determinant gives $e^*(d^{-1})=1$, $\mu^*(d^{-1})=d^{-1}\otimes d^{-1}$ and $i^*(d^{-1})=d$. Thus the formulas extend to all generators of the localized algebra.
