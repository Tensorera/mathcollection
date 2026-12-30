# GTM039 · 1.1.H

- **Statement:** [ch01-s01-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s01-ex01-exercises.tex)
- **Status:** Solved

*Algebra.* $L_xL_y=L_{xy}$ and $x\mapsto L_x$ is linear, so $B$ is an algebra of bounded operators on $A$ with unit $1$. By Exercise 1.1.E, $\Vert L_x\Vert =\Vert x\Vert$. So $x\mapsto L_x$ is an isometric isomorphism of $A$ onto a subalgebra $L_A$, which is complete and hence closed in $\mathcal L(A)$. As $(\lambda1+L_x)L_y=L_{\lambda y+xy}$ and $L_y(\lambda1+L_x)=L_{\lambda y+yx}$, $L_A$ is an ideal of $B$.

*Codimension.* If $1=L_x$, then $xy=y$ for all $y$, and by Exercise 1.1.A $x$ would be a unit of $A$. So $1\notin L_A$, $B=\mathbb C1\oplus L_A$, and the representation $\lambda1+L_x$ is unique. In particular the involution is well defined.

*Completeness.* $B$ is the sum of the closed subspace $L_A$ and a one-dimensional space, so it is closed in $\mathcal L(A)$, and complete.

*Involution.* $T\mapsto T^\ast$ is conjugate linear and $T^{\ast \ast }=T$. For $T=\lambda1+L_x$, $S=\mu1+L_y$, $ST=\lambda\mu1+L_{\lambda y+\mu x+yx}$, and $T^\ast S^\ast =\bar\lambda\bar\mu1+L_{\bar\lambda y^\ast +\bar\mu x^\ast +x^\ast y^\ast }=(ST)^\ast$.

*The $C^\ast$-condition.* For $y\in A$, $Ty=\lambda y+xy$, and

```math
(Ty)^*(Ty)=(\bar\lambda y^*+y^*x^*)(\lambda y+xy)=y^*\bigl(\bar\lambda\lambda y+\bar\lambda xy+\lambda x^*y+x^*xy\bigr)=y^*\,(T^*T)y .
```

So $\Vert Ty\Vert ^2=\Vert (Ty)^\ast (Ty)\Vert \le\Vert y\Vert ^2\Vert T^\ast T\Vert$, and $\Vert T\Vert ^2\le\Vert T^\ast T\Vert$. By Exercise 1.1.B, $B$ is a $C^\ast$-algebra. Finally $L_x^\ast =L_{x^\ast }$, so $x\mapsto L_x$ is a $\ast$-isomorphism. $\blacksquare$
