# 6 DIRICHLET'S CLASS NUMBER FORMULA

**Label:** §6 — Area of the fundamental hyperbolic sector

**Status:** Solved

[Source, lines 259–294](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch06-dirichlet-s-class-number-formula.tex#L259-L294)

For $a>0$ and $d>0$, let $\xi=x-\theta y$, $\eta=x-\theta' y$. Then $Q=a\xi\eta$ and $dx\,dy=(a/\sqrt d)d\xi\,d\eta$. Use $w=\xi\eta$ and $r=\eta/\xi$ in the positive quadrant. Since $\xi=\sqrt{w/r}$ and $\eta=\sqrt{wr}$, the absolute inverse Jacobian is $1/(2r)$. The area is

$$\frac a{\sqrt d}\int_0^{N/a}\int_1^{\varepsilon^2}\frac{dr\,dw}{2r}=\frac{N\log\varepsilon}{\sqrt d}.$$

The sector is a dilation by $\sqrt N$ of a bounded region with piecewise smooth boundary. The square-tiling estimate therefore gives $N\log\varepsilon/d^{5/2}+O(\sqrt N+1)$ points in each fixed residue pair modulo $d$.

**Source detail.** On the hyperbolic boundary the original inequality permits equality. Replacing it by a strict upper bound in the later minimum changes no area and affects at most the stated boundary error.
