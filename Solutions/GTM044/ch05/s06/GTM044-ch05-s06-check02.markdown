# Chapter V, Theorem 6.13 — Well-definedness of the differential functional

**Label:** Theorem 6.13

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch05-s06-some-elementary-function-theory-on-a-nonsingular-curve.tex#L163)

**Status:** Solved

The displayed functional has a sign error. With the printed plus sign, taking $H=p$ yields $2p_Xp_Y$ on the curve even though $p(x,y)=0$. For $p=Y-X$ this gives $-2$ instead of zero.

Use the derivation $D=p_Y\partial_X-p_X\partial_Y$. It satisfies $D(p)=0$, so it preserves $(p)$ and descends to the coordinate domain $\mathbb C[X,Y]/(p)$. The quotient rule extends it uniquely to its fraction field $K$. This proves that $D(H)(x,y)$ depends only on $h=H(x,y)$ for every representative with denominator nonzero in $K$.

The $K$-linear assignment $h^*dh\mapsto h^*D(h)$ annihilates the linearity and product relations, hence descends to $\Omega_{K/\mathbb C}$. It maps $dx$ to $p_Y(x,y)\ne0$ by separability. The equation $p_Xdx+p_Ydy=0$ then shows that $dx$ is a basis. Choosing any nonconstant $g$ in place of $x$ gives $dg\ne0$, so $df=\kappa dg$ has a unique solution $\kappa\in K$.
