# GTM176 · Problem 8-6

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

Let $s(t)$ be the arc length, $s'=|\gamma'|=:v$, and $\gamma'=vT$ with $T$ the unit tangent; the geodesic curvature is $\kappa=|D_sT|$, so $D_tT=vD_sT$. Then

```math
D_t\gamma'=v'T+v^2D_sT,\qquad\langle D_sT,T\rangle=0 .
```

So $\gamma'\wedge D_t\gamma'$: with $|a\wedge b|^2=|a|^2|b|^2-\langle a,b\rangle^2$, $|a\wedge b|$ does not change if a multiple of $a$ is added to $b$, and

```math
|\gamma'\wedge D_t\gamma'|=|vT\wedge v^2D_sT|=v^3|T||D_sT|=v^3\kappa .
```

This is the first formula. In $\mathbb R^3$, $D_t\gamma'=\gamma''$ and $|a\times b|^2=|a|^2|b|^2-(a\cdot b)^2=|a\wedge b|^2$, which gives the second. $\blacksquare$
