# GTM176 · Exercise 8.26

- **Statement:** [ch08-s10-the-gaussian-curvature-of-a-surface-is-intrinsic.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s10-the-gaussian-curvature-of-a-surface-is-intrinsic.tex)
- **Status:** Solved

*Locally isometric:* $F(u,v)=(\cos u,\sin u,v)$ maps the plane onto the cylinder with $F^\ast \overline g=(\sin^2u+\cos^2u)du^2+dv^2=du^2+dv^2$. So $F$ is a local isometry.

*Mean curvature.* For the plane $N=\partial_z$ is constant, so $s=0$ and $H=0$. For the cylinder let $N=-(x\partial_x+y\partial_y)$ (inward). $\widetilde\nabla_XN=-(X^x\partial_x+X^y\partial_y)$, so for the unit vectors $E_1=-y\partial_x+x\partial_y$ and $E_2=\partial_z$: $sE_1=-\widetilde\nabla_{E_1}N=E_1$, $sE_2=0$. So the principal curvatures are $1,0$ and $H=\frac12$; for the outward normal $H=-\frac12$. $\blacksquare$
