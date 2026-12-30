# GTM176 · Exercise 8.8

- **Statement:** [ch08-s01-the-second-fundamental-form.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s01-the-second-fundamental-form.tex)
- **Status:** Solved

*$\nabla^F_XB$ is a section of $F$:* it is $\mathbb R$-bilinear in $Y,Z$, and for $f\in C^\infty(M)$

```math
(\nabla_X^FB)(fY,Z)=\nabla_X^\perp(fB(Y,Z))-B(f\nabla_XY+(Xf)Y,Z)-fB(Y,\nabla_XZ)=f(\nabla_X^FB)(Y,Z),
```

since the terms $(Xf)B(Y,Z)$ cancel; the same for $Z$. The values are smooth sections of $NM$. So it is a smooth section of $F$.

*Linearity over $C^\infty(M)$ in $X$:* clear, since $\nabla^\perp$ and $\nabla$ have this property. *Linearity over $\mathbb R$ in $B$:* clear. *Product rule:* $(\nabla_X^F(fB))(Y,Z)=\nabla^\perp_X(fB(Y,Z))-fB(\nabla_XY,Z)-fB(Y,\nabla_XZ)=f(\nabla^F_XB)(Y,Z)+(Xf)B(Y,Z)$. $\blacksquare$
