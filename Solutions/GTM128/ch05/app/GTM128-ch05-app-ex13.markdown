# GTM128 · A.13

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved

The usual example is $f(x,y)=\frac{xy(x^2-y^2)}{x^2+y^2}$, $f(0,0)=0$.

**Classical derivatives.** For $(x,y)\ne0$

```math
f_x=\frac{y(x^4+4x^2y^2-y^4)}{r^4},\qquad f_y=\frac{x(x^4-4x^2y^2-y^4)}{r^4},\qquad f_{xy}=f_{yx}=G:=\frac{x^6+9x^4y^2-9x^2y^4-y^6}{r^6} .
```

$f_x(0,0)=f_y(0,0)=0$, and $f_x$, $f_y$ are homogeneous of degree $1$, so $f\in C^1(\mathbb R^2)$. As $f_x(0,y)=-y$ and $f_y(x,0)=x$, the second derivatives at the origin are

```math
\partial_y(\partial_xf)(0,0)=-1,\qquad\partial_x(\partial_yf)(0,0)=1 .
```

**Distribution derivatives.** $f$ is $C^1$, so the first distribution derivatives are $f_x$ and $f_y$. For $\psi\in C_0^\infty(\mathbb R^2)$

```math
\langle\partial_yf_x,\psi\rangle=-\lim_{\varepsilon\to0}\int_{r>\varepsilon}f_x\psi_y\,dx\,dy=\lim_{\varepsilon\to0}\Bigl(\int_{r>\varepsilon}G\psi\,dx\,dy+O(\varepsilon\cdot\varepsilon)\Bigr)=\int G\psi\,dx\,dy,
```

since $|f_x|\le C\varepsilon$ on the circle of length $2\pi\varepsilon$, and $G$ is bounded. The same computation gives $\partial_xf_y=G$. So both mixed distribution derivatives are the same bounded function $G$. They must be equal in any case: $\langle\partial_x\partial_yf,\psi\rangle=\langle f,\psi_{xy}\rangle=\langle\partial_y\partial_xf,\psi\rangle$. The different values at the single point $(0,0)$ do not matter, because $G$ is defined only up to null sets. $G$ has no limit at $0$, for it is homogeneous of degree $0$ with $G=1$ on the $x$-axis and $G=-1$ on the $y$-axis. $\square$
