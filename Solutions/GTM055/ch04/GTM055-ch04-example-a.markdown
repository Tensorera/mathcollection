# Chapter 4 · Example A.

**Label:** Example A.

[Embedded verification](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L265-L275)

**Status:** Solved

Put $f(t)=t/(1+t)$ for $t\ge0$. It is strictly increasing, vanishes exactly at zero and is positive elsewhere. Thus $\rho'=f\circ\rho$ is symmetric and separates points. For $u,v\ge0$, monotonicity gives $f(u+v)\le f(u+v+uv)$. Moreover

```math
f(u)+f(v)-f(u+v+uv)=\frac{uv}{(1+u)(1+v)}\ge0.
```

Together these are the two printed inequalities. Applying them with $u=\rho(x,y)$ and $v=\rho(y,z)$ and using the triangle inequality for $\rho$ gives $\rho'(x,z)\le\rho'(x,y)+\rho'(y,z)$.

For every $r>0$, strict monotonicity gives $B_{\rho'}(x,f(r))=B_\rho(x,r)$. Conversely every radius $0<s<1$ equals $f(s/(1-s))$, and balls of radius at least one for $\rho'$ are all of $X$. The two metrics therefore induce the same topology.
