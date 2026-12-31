# Chapter 4 · J.

**Label:** J.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L130-L136)

**Status:** Solved

Equiconvergence with the constant sequence $x_0$ means exactly $\rho(x_n,x_0)\to0$. If $\rho(x_n,y_n)\to0$ and $x_n$ is Cauchy, then

```math
\rho(y_n,y_m)\le\rho(y_n,x_n)+\rho(x_n,x_m)+\rho(x_m,y_m),
```

which tends to zero as both indices tend to infinity. Also $\rho(y_n,x_0)\le\rho(y_n,x_n)+\rho(x_n,x_0)$, so convergence passes to the same limit. Symmetry gives both reverse implications.

Take an arbitrary Cauchy sequence $x_n$ in $X$. Density supplies $a_n\in A$ with $\rho(x_n,a_n)<1/n$. The sequences are equiconvergent, so $a_n$ is Cauchy. By hypothesis it converges to some point of $X$. The same point is the limit of $x_n$, proving completeness.
