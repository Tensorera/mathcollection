# GTM060 · App. 1 G, 1

- **Statement:** [back01-ss07-g-covariant-differentiation.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss07-g-covariant-differentiation.tex)
- **Status:** Solved
- **Statement issue:** property 4 is printed without its number

We use that parallel translation satisfies a linear equation $\dot\zeta=-\Gamma(x)(\dot x)\zeta$ (in local coordinates), with $\Gamma(x)(\xi)$ linear in $\xi$, and preserves scalar products.

**Formula for $\nabla$.** Let $x(t)$ be a curve with $\dot x(0)=\xi$, and let $P_t:TM_{x(t)}\to TM_x$ be the translation back. Then $P_t=E+t\thinspace \Gamma(\xi)+o(t)$ in coordinates, so

```math
\nabla_\xi v=\frac{d}{dt}\Big|_0P_tv(x(t))=\partial_\xi v+\Gamma(x)(\xi)\,v .\tag{A}
```

**1.** Formula (A) is linear in $\xi$ and in $v$.

**2.** $P_t$ is linear, so $P_t(f(x(t))v(x(t)))=f(x(t))P_tv(x(t))$; differentiating the product at $t=0$ gives $\nabla_\xi(fv)=(L_\xi f)v+f\nabla_\xi v$.

**3.** $P_t$ is an isometry, so $\langle v,w\rangle(x(t))=\langle P_tv(x(t)),P_tw(x(t))\rangle$. The derivative at $t=0$ is $\langle\nabla_\xi v,w\rangle+\langle v,\nabla_\xi w\rangle$.

**4.** We show that $\Gamma(x)(\xi)\eta=\Gamma(x)(\eta)\xi$. Introduce near $x$ geodesic coordinates: a point is given by the vector $\mathbf u\in TM_x$ (with euclidean coordinates) such that it is reached at the time $1$ along the geodesic with initial velocity $\mathbf u$. In these coordinates the geodesics through $x$ are the lines $t\mathbf u$, and the metric at $x$ is $\delta_{ij}$. By the construction in subsection D, the velocity of a geodesic is translated parallelly along it. So the constant vector $\mathbf u$ is parallel along $t\mathbf u$, and $\Gamma(0)(\mathbf u)\mathbf u=0$ for all $\mathbf u$. Let $\zeta(t)$ be the translation along $t\mathbf u$ of a vector $\mathbf v$. In the construction the plane of $\mathbf u,\mathbf v$ gives at the first step the surface which in the geodesic coordinates is the plane spanned by $\mathbf u,\mathbf v$; the first step $\Delta$ keeps the vector in this plane exactly, with its length and its angle to $\mathbf u$. So $\dot\zeta(0)$ lies in the plane of $\mathbf u,\mathbf v$: $\Gamma(0)(\mathbf u)\mathbf v\in\mathop{\mathrm{span}}(\mathbf u,\mathbf v)$. In this plane the metric in geodesic coordinates at the distance $r$ from $0$ has the form $dr^2+G\thinspace d\phi^2$ with $\sqrt G=r+O(r^3)$ (geodesic polar coordinates on a smooth surface), so it differs from the euclidean one by $O(r^2)$. As the length of the vector and its angle to $\mathbf u$ are constant, its euclidean components change by $O(t^2)$ only. So $\Gamma(0)(\mathbf u)\mathbf v=0$ for all $\mathbf u,\mathbf v$.

So in geodesic coordinates with centre $x$, $\nabla_\xi v=\partial_\xi v$ at the point $x$. Therefore at $x$

```math
\nabla_vw-\nabla_wv=\partial_vw-\partial_wv,
```

whose $j$-th component is $\sum_iv_i\frac{\partial w_j}{\partial x_i}-w_i\frac{\partial v_j}{\partial x_i}=[w,v]_ j$ by the formula of Section 39C for the bracket with $L_{[w,v]}=L_vL_w-L_wL_v$. Both sides are defined invariantly, so the equality holds in general, at every point $x$. $\blacksquare$
