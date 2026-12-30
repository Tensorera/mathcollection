# GTM176 · Problem 8-28

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

**(a)** The vector field $N_p=\frac pR$ along $\mathbb H^n(R)$ is a unit normal, $\overline q(N,N)=-1$. For $X$ tangent to $\mathbb H^n(R)$, $\overline\nabla_XN=\frac1RX$. By the Weingarten equation of Problem 8-19(c) $sX=\frac1RX$, so $h=\frac1Rg$ (at the point $(0,\dots,0,R)$ and at every other). $\mathbb R^{n,1}$ is flat, so by 8-19(d)

```math
Rm=-\tfrac12h\odot h=-\tfrac1{2R^2}\,g\odot g,
```

where $\odot$ is the Kulkarni–Nomizu product. By Proposition 8.36 the sectional curvature is constant, equal to $-1/R^2$.

**(b)** $\breve g_R=e^{2f}\overline g$ with $f=\log(2R^2)-\log(R^2-|u|^2)$. $\partial_if=\frac{2u^i}{R^2-|u|^2}$, so at the origin $df=0$ and $\overline\nabla^2f=\frac2{R^2}\overline g$; $e^{2f(0)}=4$. By (7.44) at the origin

```math
\widetilde{Rm}=4\Big(0-\frac2{R^2}\overline g\odot\overline g\Big)=-\frac8{R^2}\overline g\odot\overline g=-\frac1{2R^2}\,\breve g_R\odot\breve g_R,
```

since $\breve g_R=4\overline g$ there. So all sectional curvatures at the origin are $-1/R^2$. Hyperbolic space is homogeneous, so this holds at every point. $\blacksquare$
