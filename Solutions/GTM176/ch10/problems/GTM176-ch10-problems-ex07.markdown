# GTM176 · Problem 10-7

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved

Let $J$ be a Jacobi field along a geodesic $\gamma:[a,b]\to M$ with $J(a)=0=J(b)$. Then

```math
\frac{d^2}{dt^2}|J|^2=2|D_tJ|^2+2\langle D_t^2J,J\rangle=2|D_tJ|^2-2Rm(J,\gamma',\gamma',J)\ge0,
```

because $Rm(J,\gamma',\gamma',J)$ is a sectional curvature times $|J\wedge\gamma'|^2$, or $0$. So $|J|^2$ is a nonnegative convex function which vanishes at $a$ and $b$, hence it is identically zero. So no two points are conjugate along $\gamma$. $\blacksquare$
