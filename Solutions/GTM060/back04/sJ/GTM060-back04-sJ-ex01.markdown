# GTM060 · App. 4 J, 1

- **Statement:** [back04-ss10-j-computational-formulas.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back04-ss10-j-computational-formulas.tex)
- **Status:** Solved
- **Statement issue:** in the text of the solution "$x=\lambda x\thinspace dy+\lambda\thinspace dz$" should be $\alpha=\lambda x\thinspace dy+\lambda\thinspace dz$

The contact form is $\omega=x\thinspace dy+dz$, $x=(x_1,\dots,x_n)$, $y=(y_1,\dots,y_n)$. We look for a field $X=(\dot x,\dot y,\dot z)$ whose flow preserves the contact planes and with $K=\omega(X)$.

**Direct derivation.** The flow preserves the field of planes $\omega=0$ if and only if $L_X\omega=f\omega$ for a function $f$. By the homotopy formula, $L_X\omega=d(\omega(X))+i_Xd\omega=dK+i_X(dx\wedge dy)=dK+\dot x\thinspace dy-\dot y\thinspace dx$. So we need

```math
K_xdx+K_ydy+K_zdz+\dot x\,dy-\dot y\,dx=f(x\,dy+dz).
```

Comparing the coefficients: $dz$: $f=K_z$; $dx$: $\dot y=K_x$; $dy$: $\dot x=-K_y+xK_z$. From $K=\omega(X)=x\dot y+\dot z$: $\dot z=K-xK_x$. So

```math
\dot x=-K_y+xK_z,\qquad\dot y=K_x,\qquad\dot z=K-xK_x .
```

Conversely, for any $K$ this field satisfies all the conditions.

**By the symplectification** (as in the hint): with $\mathbf p=(p,p_0)=(\lambda x,\lambda)$, $\mathbf q=(q,q_0)=(y,z)$ the form $\alpha=\lambda\omega$ is $\mathbf p\thinspace d\mathbf q$, and $H(\mathbf p,\mathbf q)=p_0K(p/p_0,q,q_0)$. At $p_0=1$: $H_p=K_x$, $H_{p_0}=K-xK_x$, $H_q=K_y$, $H_{q_0}=K_z$. Hamilton's equations give $\dot y=H_p=K_x$, $\dot z=H_{p_0}=K-xK_x$, $\dot\lambda=-H_{q_0}=-K_z$ and $(\lambda x)^\cdot=-H_q=-K_y$, so $\dot x=-K_y-x\dot\lambda=-K_y+xK_z$, the same result. $\blacksquare$
