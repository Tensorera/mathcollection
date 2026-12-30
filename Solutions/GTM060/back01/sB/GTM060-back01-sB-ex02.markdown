# GTM060 · App. 1 B, 2

- **Statement:** [back01-ss02-b-the-curvature-form.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss02-b-the-curvature-form.tex)
- **Status:** Solved

Let $U$ be a neighbourhood with a smooth orthonormal oriented frame $\mathbf e_1,\mathbf e_2$. Let $\nabla$ be the covariant derivative of the metric and

```math
\theta(\xi)=\langle\nabla_\xi\mathbf e_1,\mathbf e_2\rangle,\qquad\nabla_\xi\mathbf e_1=\theta(\xi)\mathbf e_2,\quad\nabla_\xi\mathbf e_2=-\theta(\xi)\mathbf e_1 ,
```

a smooth 1-form on $U$.

**Parallel translation in terms of $\theta$.** Let a geodesic with unit tangent $T=\cos\chi\thinspace \mathbf e_1+\sin\chi\thinspace \mathbf e_2$ be given. The equation of geodesics is $\nabla_TT=0$, and

```math
\nabla_TT=(\dot\chi+\theta(T))(-\sin\chi\,\mathbf e_1+\cos\chi\,\mathbf e_2),
```

so $\dot\chi=-\theta(T)$. A vector translated along the geodesic makes a constant angle with $T$; so its angle $\psi$ with $\mathbf e_1$ satisfies $d\psi=-\theta$ along the geodesic. This holds on every arc of a broken geodesic and, by passing to the limit, for every smooth curve $\gamma$: $\Delta\psi=-\int_\gamma\theta$.

**Formula (1).** Let $D\subset U$ be a region with (piecewise smooth) boundary. The rotation of a vector after translation along $\partial D$ is

```math
\varphi(D)=-\oint_{\partial D}\theta=-\int_Dd\theta .
```

So with the differential 2-form $\Omega=-d\theta$ we have $\varphi(D)=\int_D\Omega$.

**Formula (2).** Let $\Pi_\varepsilon$ be the curvilinear parallelogram obtained from $\varepsilon\xi,\varepsilon\eta$ by any local coordinate identification with differential $E$ at $x$. As in Section 36B, the integral of a 2-form over $\Pi_\varepsilon$ is $\varepsilon^2\Omega(\xi,\eta)+o(\varepsilon^2)$. So the limit in (2) exists, is equal to the value of the differential form $\Omega=-d\theta$ on $\xi,\eta$, and does not depend on the identification. The frame does not enter into (2) (the angle of rotation of a plane is the same for all vectors and does not depend on the reference direction), so $\Omega$ does not depend on the frame, and the forms constructed in different $U$ agree on the intersections: $\Omega$ is defined on the whole oriented surface.

**Large regions.** If $D$ is not contained in one $U$, divide it into small parts $D_i$ by a net of curves. The angles for the boundaries add up, since rotations of a plane commute and the inner arcs are traversed twice in opposite directions (for a simply connected $D$ one passes from $\partial D$ to the product of small loops, joined to the starting point by paths). So (1) holds for $D$, the angle being understood modulo $2\pi$, or as the sum of the small angles. $\blacksquare$
