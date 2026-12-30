# GTM060 · App. 1 E, 2

- **Statement:** [back01-ss05-e-the-curvature-tensor.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss05-e-the-curvature-tensor.tex)
- **Status:** Solved

Take local coordinates $x_1,\dots,x_n$ with $x=0$ at the given point, and a frame of vector fields. The components $\zeta$ of a parallel translated vector satisfy $\dot\zeta=-\Gamma(\dot x)\zeta$, where $\Gamma=\sum\Gamma_i(x)\thinspace dx_i$ is a 1-form with values in $n\times n$ matrices. Consider the closed curve $\partial\Pi_\varepsilon$, of length $O(\varepsilon)$, starting at $0$. Solving the equation by successive approximations,

```math
\zeta(\text{end})=\Big(E-\oint\Gamma+\iint_{s>s'}\Gamma(\dot x(s))\,\Gamma(\dot x(s'))\,ds'\,ds+O(\varepsilon^3)\Big)\zeta(0).
```

*First integral.* By Stokes' formula and Section 36, $\oint\Gamma=\int_{\Pi_\varepsilon}d\Gamma=\varepsilon^2d\Gamma(\xi,\eta)+o(\varepsilon^2)$.

*Second integral.* Up to $O(\varepsilon^3)$ we may take $\Gamma_i$ at $0$: it is $\sum_{i,j}\Gamma_i\Gamma_j\oint x_j\thinspace dx_i$, since $\int_{s'\lt s}\dot x_j(s')ds'=x_j(s)$. And $\oint x_jdx_i=\int_{\Pi_\varepsilon}dx_j\wedge dx_i=-\varepsilon^2(dx_i\wedge dx_j)(\xi,\eta)+o(\varepsilon^2)$.

So

```math
A_\varepsilon=E-\varepsilon^2\big(d\Gamma+\Gamma\wedge\Gamma\big)(\xi,\eta)+o(\varepsilon^2),\qquad\Gamma\wedge\Gamma=\sum_{i,j}\Gamma_i\Gamma_j\,dx_i\wedge dx_j .
```

Hence the limit exists, and $\Omega=-(d\Gamma+\Gamma\wedge\Gamma)$: a differential 2-form with values in matrices, i.e. bilinear and skew-symmetric in $\xi,\eta$ and smooth in $x$. In the computation only $\int_{\Pi_\varepsilon}\alpha=\varepsilon^2\alpha(\xi,\eta)+o(\varepsilon^2)$ was used for 2-forms $\alpha$, and this holds for any identification of $TM_x$ with $M$ near $x$ whose differential at $0$ is the identity (Section 36C). So $\Omega$ does not depend on the choice of the coordinates in the construction.

The values are skew-symmetric operators: $A_\varepsilon$ is orthogonal by the first problem of subsection D, so $E=A_\varepsilon^TA_\varepsilon=E+\varepsilon^2(\Omega^T+\Omega)+o(\varepsilon^2)$ and $\Omega^T=-\Omega$ (with respect to the scalar product of $TM_x$). $\blacksquare$
