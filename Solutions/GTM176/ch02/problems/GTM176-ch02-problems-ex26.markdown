# GTM176 · Problem 2-26

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

Let $D(u)=\int_M|\mathop{\mathrm{grad}}u|^2dV_g$. For $f\in C^\infty(M)$ with $f|_ {\partial M}=0$ and $\varepsilon\in\mathbb R$

```math
D(u+\varepsilon f)=D(u)+2\varepsilon\int_M\langle\mathop{\mathrm{grad}}u,\mathop{\mathrm{grad}}f\rangle dV_g+\varepsilon^2D(f)=D(u)-2\varepsilon\int_Mf\Delta u\,dV_g+\varepsilon^2D(f),\qquad(*)
```

by Problem 2-22(b) (with $f$ in place of $u$ and $X=\mathop{\mathrm{grad}}u$; the boundary term vanishes).

If $u$ is harmonic, then $D(u+f)=D(u)+D(f)\ge D(u)$ for every such $f$, and every function with the same boundary values as $u$ is $u+f$. So $u$ minimizes $D$.

If $u$ minimizes $D$, the quadratic function $(\ast )$ of $\varepsilon$ has a minimum at $0$, so $\int_Mf\Delta u\thinspace dV_g=0$ for all $f$ vanishing on $\partial M$. If $\Delta u(p)\neq0$ for some $p$, then by continuity we may take $p$ in the interior, and choose a bump function $f\ge0$ supported in a small neighborhood of $p$ in the interior where $\Delta u$ has constant sign, $f(p)\gt 0$. Then $\int f\Delta u\ne0$, a contradiction. So $\Delta u\equiv0$. $\blacksquare$
