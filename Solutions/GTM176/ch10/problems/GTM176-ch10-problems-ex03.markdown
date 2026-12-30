# GTM176 · Problem 10-3

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved

Let $\gamma$ be a unit-speed geodesic in a manifold with constant sectional curvature $c$, $(E_1,\dots,E_{n-1})$ parallel orthonormal normal fields along $\gamma$. By Proposition 8.36, for $J$ normal, $R(J,\gamma')\gamma'=cJ$, and $R(\gamma',\gamma')\gamma'=0$. The function $s_c$ satisfies $s_c''+cs_c=0$, $s_c(0)=0$, $s_c'(0)=1$, and $s_c'$ satisfies the same equation with $s_c'(0)=1$, $s_c''(0)=0$. So the following $2n$ fields are Jacobi fields:

```math
\gamma'(t),\quad t\gamma'(t),\quad s_c(t)E_i(t),\quad s_c'(t)E_i(t)\qquad(1\le i\le n-1).
```

Their initial data $(J(0),D_tJ(0))$ are $(\gamma',0),(0,\gamma'),(0,E_i),(E_i,0)$, a basis of $T_pM\oplus T_pM$. So they form a basis of the $2n$-dimensional space $\mathfrak J(\gamma)$. Explicitly $s_c'(t)=1$ for $c=0$, $\cos\frac tR$ for $c=\frac1{R^2}$, $\cosh\frac tR$ for $c=-\frac1{R^2}$. $\blacksquare$
