# GTM060 · App. 1 H, 3

- **Statement:** [back01-ss08-h-the-jacobi-equation.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss08-h-the-jacobi-equation.tex)
- **Status:** Solved

**Sphere, $K=R^{-2}$.** $\ddot y=-y/R^2$, so $y=A\sin\big(\frac tR+\alpha\big)$. The deviation of a close geodesic oscillates and does not exceed its amplitude $A=\sqrt{y(0)^2+R^2\dot y(0)^2}$. Neighbouring geodesics intersect the given one again and again, at distances $\pi R$ from one intersection to the next: great circles meet at antipodal points. The geodesic is stable in the sense that close initial data give geodesics that stay close.

**Lobachevsky plane, $K=-1$.** $\ddot y=y$, so

```math
y=\frac{y(0)+\dot y(0)}2e^t+\frac{y(0)-\dot y(0)}2e^{-t}.
```

If $\dot y(0)\ne-y(0)$, the distance grows exponentially. The exceptional solutions $y=Ce^{-t}$ correspond to geodesics asymptotic to the given one as $t\to+\infty$, and those with $y=Ce^t$ are asymptotic as $t\to-\infty$. A nonzero solution vanishes at most once, so two geodesics intersect at most once. Close geodesics diverge exponentially: the geodesics are unstable, and small errors in the initial conditions grow by the factor $e$ on each unit of length. $\blacksquare$
