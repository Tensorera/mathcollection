# GTM060 · App. 1 B, 1

- **Statement:** [back01-ss02-b-the-curvature-form.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss02-b-the-curvature-form.tex)
- **Status:** Solved

**Plane.** Translation along straight segments leaves a vector parallel to itself, so $\varphi(D)=0$ for every $D$ and $\Omega=0$.

**Sphere of radius $R$.** Rotations of the sphere preserve the metric, so they preserve $\Omega$ and $dS$. As they act transitively on the points, $\Omega=c\thinspace dS$ with a constant $c$. For the triangle with three right angles the area is $\frac18\cdot4\pi R^2=\frac{\pi R^2}2$, and the angle is $\varphi=\frac\pi2$ in the direction of the circuit (first problem of subsection A). So $c=R^{-2}$ and $\Omega=R^{-2}dS$.

**Lobachevsky plane.** By the preceding problem the angle $\psi$ of a translated vector with the $x$-axis satisfies $d\psi=-dx/y$. For a region $D$ with positively oriented boundary

```math
\varphi(D)=-\oint_{\partial D}\frac{dx}y=-\iint_Dd\Big(\frac1y\Big)\wedge dx=\iint_D\frac{dy\wedge dx}{y^2}=-\iint_D\frac{dx\,dy}{y^2}.
```

The area element of the metric $ds^2=(dx^2+dy^2)/y^2$ is $dS=\frac{dx\wedge dy}{y^2}$. So $\Omega=-dS$. $\blacksquare$
