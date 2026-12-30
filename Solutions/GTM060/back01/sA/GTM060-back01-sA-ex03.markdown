# GTM060 · App. 1 A, 3

- **Statement:** [back01-ss01-a-parallel-translation-on-surfaces.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss01-a-parallel-translation-on-surfaces.tex)
- **Status:** Solved

The metric is conformal to the euclidean one, so angles are euclidean angles. Let $\psi$ be the angle of the translated vector with the $x$-axis. We find how $\psi$ changes along geodesics.

*Semicircles.* On the geodesic $x=c+\rho\cos\theta$, $y=\rho\sin\theta$ the tangent, for motion to the right, has the angle $\chi=\theta-\frac\pi2$ with the $x$-axis. So $d\chi=d\theta$, and $dx=-\rho\sin\theta\thinspace d\theta=-y\thinspace d\theta$, hence $d\chi=-dx/y$. *Vertical lines:* $\chi$ is constant and $dx=0$, so again $d\chi=-dx/y$.

Under translation along a geodesic the angle with the geodesic is constant, so

```math
d\psi=-\frac{dx}y
```

along every geodesic arc, and hence along every broken line of geodesics and, in the limit, along every smooth curve (the right side is a 1-form, and its integrals over inscribed geodesic broken lines tend to the integral over the curve).

Along the line $y=1$ from $x=0$ to $x=t$: $\psi(t)-\psi(0)=-t$. The vector turns by $t$ radians clockwise, i.e. in the direction from the $y$-axis towards the $x$-axis. Its length is preserved. $\blacksquare$
