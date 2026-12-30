# GTM176 · Exercise 12.26

- **Statement:** [ch12-s06-manifolds-of-positive-curvature.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s06-manifolds-of-positive-curvature.tex)
- **Status:** Solved

By Problem 8-1(b) with respect to the upward normal all principal curvatures are positive. So the scalar second fundamental form $h$ is positive definite. By the Gauss equation in $\mathbb R^{n+1}$, for orthonormal $v,w$

```math
\sec(v,w)=h(v,v)h(w,w)-h(v,w)^2>0
```

by the Cauchy–Schwarz inequality for the inner product $h$ (strict, as $v,w$ are independent). For $n\ge2$ and a unit vector $v$, $Rc(v,v)$ is a sum of $n-1\ge1$ sectional curvatures (Proposition 8.32), so it is positive. $M$ is not compact, since it is unbounded. (This does not contradict Myers's theorem: the curvatures tend to $0$ at infinity.) $\blacksquare$
