# GTM060 · App. 1 G, 2

- **Statement:** [back01-ss07-g-covariant-differentiation.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss07-g-covariant-differentiation.tex)
- **Status:** Solved

Denote $R(\xi,\eta)\zeta=\nabla_\xi\nabla_\eta\zeta-\nabla_\eta\nabla_\xi\zeta-\nabla_{[\eta,\xi]}\zeta$; with the sign of the bracket used in the book, $L_{[\eta,\xi]}=L_\xi L_\eta-L_\eta L_\xi$. We have to show $\Omega(\xi_0,\eta_0)\zeta_0=-R(\xi,\eta)\zeta$.

**$R$ depends only on the values at the point.** By Problem 1, for a function $f$: $R(\xi,\eta)(f\zeta)=fR(\xi,\eta)\zeta$, because the terms $(L_\xi f)\nabla_\eta\zeta$, $(L_\eta f)\nabla_\xi\zeta$ cancel and $(L_\xi L_\eta-L_\eta L_\xi-L_{[\eta,\xi]})f=0$. Also $R(f\xi,\eta)\zeta=fR(\xi,\eta)\zeta$: here $\nabla_\eta(f\nabla_\xi\zeta)=(L_\eta f)\nabla_\xi\zeta+f\nabla_\eta\nabla_\xi\zeta$ and $[\eta,f\xi]=f[\eta,\xi]-(L_\eta f)\xi$, and the terms with $L_\eta f$ cancel. The same holds for $\eta$ by skew symmetry. So $R$ is linear over functions in all arguments, and its value at a point depends only on the values of $\xi,\eta,\zeta$ there.

So we may choose convenient fields. Take $\xi_0,\eta_0$ independent (otherwise both sides vanish) and coordinates $(s,t,\dots)$ with centre $x$ such that $\xi=\partial_s$, $\eta=\partial_t$ are coordinate fields with the given values at $x$; $[\eta,\xi]=0$. On the surface of the coordinates $(s,t)$ define $\zeta$ as follows: $\zeta(0,0)=\zeta_0$; translate it parallelly along the $s$-axis, and then from each point $(s,0)$ along the line $s=$ const. Then $\nabla_\eta\zeta=0$ everywhere and $\nabla_\xi\zeta=0$ for $t=0$.

**The circuit.** Go around the square with side $\varepsilon$: along $\xi$ to $(\varepsilon,0)$, along $\eta$ to $(\varepsilon,\varepsilon)$. The translated vector is $\zeta(\varepsilon,\varepsilon)$, by the choice of $\zeta$. Now translate back along the line $t=\varepsilon$ to $(0,\varepsilon)$; let $w(s)$ be the translated vector, $w(\varepsilon)=\zeta(\varepsilon,\varepsilon)$. For the field $\zeta$ on this line: $\nabla_\eta(\nabla_\xi\zeta)=\nabla_\xi\nabla_\eta\zeta-R(\xi,\eta)\zeta=-R(\xi,\eta)\zeta$, and $\nabla_\xi\zeta=0$ at $t=0$, so $\nabla_\xi\zeta=-\varepsilon R(\xi,\eta)\zeta+O(\varepsilon^2)$ on the line $t=\varepsilon$. The difference $\zeta-w$ vanishes at $s=\varepsilon$ and has the covariant derivative $-\varepsilon R\zeta+O(\varepsilon^2)$, so at $s=0$ it is $\varepsilon^2R\zeta_0+O(\varepsilon^3)$. So $w(0)=\zeta(0,\varepsilon)-\varepsilon^2R(\xi,\eta)\zeta+O(\varepsilon^3)$. Finally translate down along $s=0$; there $\zeta$ is parallel, so $\zeta(0,\varepsilon)$ goes to $\zeta_0$. The result of the circuit is

```math
A_\varepsilon\zeta_0=\zeta_0-\varepsilon^2R(\xi,\eta)\zeta_0+O(\varepsilon^3).
```

By the definition of the curvature tensor $\Omega(\xi_0,\eta_0)\zeta_0=-R(\xi,\eta)\zeta$, that is

```math
\Omega(\xi_0,\eta_0)\zeta_0=-\nabla_\xi\nabla_\eta\zeta+\nabla_\eta\nabla_\xi\zeta+\nabla_{[\eta,\xi]}\zeta .\qquad\blacksquare
```
