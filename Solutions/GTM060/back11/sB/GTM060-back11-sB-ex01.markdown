# GTM060 · App. 11 B

- **Statement:** [back11-ss02-b-the-morse-and-maslov-indices.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back11-ss02-b-the-morse-and-maslov-indices.tex)
- **Status:** Solved

The lagrangian manifold is the circle $p^2+q^2=1$ projected onto the $q$-axis. The singular points of the projection are those with $\frac{dq}{dt}=0$: $q=\pm1$, $p=0$, i.e. $t=\frac\pi2$ and $t=\frac{3\pi}2$. Near them $p$ is a coordinate on the curve, and the sign of

```math
\frac{\partial q}{\partial p}=\frac{dq/dt}{dp/dt}=\frac{\cos t}{-\sin t}=-\cot t
```

determines the sides: the side with $\partial q/\partial p\gt 0$ is positive.

- At $t=\frac\pi2$: for $t$ slightly less than $\frac\pi2$, $-\cot t\lt 0$; for $t$ slightly greater, $-\cot t\gt 0$. The passage is from the negative to the positive side: $+1$.
- At $t=\frac{3\pi}2$: $\cot$ has the period $\pi$, so again the passage is from negative to positive: $+1$.

The ends $t=0,2\pi$ are nonsingular points, and the crossings are at nonzero angles ($-\cot t$ has a simple zero). So the index is $+2$. $\blacksquare$
