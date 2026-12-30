# GTM176 · Problem 9-6

- **Statement:** [ch09-s03-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch09-s03-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** $M\ne\varnothing$

$|x|^2$ attains its maximum on the compact $M$ at a point $p$; $|p|=R\gt 0$ since $M$ is not a point. For $v\in T_pM$, $0=v(|x|^2)=2\langle v,p\rangle$, so $N=-p/R$ is a unit normal at $p$. Let $|v|=1$ and let $\gamma$ be the unit-speed geodesic of $M$ with $\gamma(0)=p$, $\gamma'(0)=v$. $\gamma''(0)=h(v,v)N$, so

```math
0\ge\tfrac12\frac{d^2}{dt^2}\Big|_0|\gamma|^2=|\gamma'|^2+\langle\gamma'',\gamma\rangle=1-R\,h(v,v).
```

So $h(v,v)\ge\frac1R$ for all unit $v\in T_pM$. Both principal curvatures at $p$ are $\ge\frac1R$, and $K(p)\ge\frac1{R^2}\gt 0$. $\blacksquare$
