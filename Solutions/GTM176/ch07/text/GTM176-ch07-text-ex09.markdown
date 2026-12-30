# GTM176 · Exercise 7.9

- **Statement:** [ch07-s03-flat-manifolds.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch07-s03-flat-manifolds.tex)
- **Status:** Solved

Let $M_k=\lbrace x\in C_\varepsilon:x^{k+1}=\dots=x^n=0\rbrace$. We show by induction on $k$ that $V$ is smooth on $M_k\cong(-\varepsilon,\varepsilon)^k$.

$k=1$: $V$ is the solution of a linear ODE with smooth coefficients along the $x^1$-axis, so it is smooth in $x^1$.

Suppose $V$ is smooth on $M_k$. For $y=(x^1,\dots,x^k)$, the components of $V$ along the line $t\mapsto(y,t,0,\dots,0)$ satisfy

```math
\frac{dV^j}{dt}=-\Gamma^j_{k+1,l}(y,t,0)\,V^l,\qquad V^j(0)=V^j(y,0,0).
```

Regard $y$ as additional variables with $\frac{dy}{dt}=0$: this is a system of ODEs with smooth right side, whose initial conditions depend smoothly on $y$ by the induction hypothesis. By smooth dependence of solutions on initial conditions (Theorem 4.31 gives existence on the whole interval) $V^j(y,t)$ is a smooth function of $(y,t)$. So $V$ is smooth on $M_{k+1}$. For $k=n$: $V$ is smooth on $C_\varepsilon$. $\blacksquare$
