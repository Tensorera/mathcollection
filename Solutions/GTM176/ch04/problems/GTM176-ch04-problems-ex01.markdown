# GTM176 · Problem 4-1

- **Statement:** [ch04-s11-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s11-ex01-problems.tex)
- **Status:** Solved

$\nabla_v^\top Y=\pi^\top(\overline\nabla_v\widetilde Y)$, where $\widetilde Y$ is a smooth extension of $Y$ to a neighborhood of $p$ in $\mathbb R^n$.

**(a)** Let $\widetilde Y_1,\widetilde Y_2$ be two extensions. The component functions of $\widetilde Y_1-\widetilde Y_2$ vanish on $M$ near $p$. For $v\in T_pM$ and a smooth function $f$ vanishing on $M$ near $p$, $vf=0$ (Proposition A.28). So $\overline\nabla_v(\widetilde Y_1-\widetilde Y_2)=v(\widetilde Y_1^i-\widetilde Y_2^i)\partial_i=0$.

**(b)** Let $F(x)=b+Ax$. $F$ is an isometry and $dF_p=A$ at every point, so $F_\ast \widetilde Y$, $(F_\ast \widetilde Y)_ {F(x)}=A\widetilde Y_x$, is an extension of $F_\ast Y$. With $\widetilde v=dF_p(v)=Av$,

```math
\overline\nabla_{\widetilde v}(F_*\widetilde Y)=\frac d{dt}\Big|_0(F_*\widetilde Y)(F(p+tv))=\frac d{dt}\Big|_0A\widetilde Y_{p+tv}=A\,\overline\nabla_v\widetilde Y .
```

$A$ maps $T_pM$ onto $T_{F(p)}\widetilde M$ and, being orthogonal, $N_pM$ onto $N_{F(p)}\widetilde M$. So it commutes with the tangential projections: $\pi^\top(A\overline\nabla_v\widetilde Y)=A\pi^\top(\overline\nabla_v\widetilde Y)$. This is $\nabla^\top_{dF_p(v)}(F_\ast Y)=dF_p(\nabla^\top_vY)$. $\blacksquare$
