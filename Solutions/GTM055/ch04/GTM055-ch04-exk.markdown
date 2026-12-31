# Chapter 4 · K.

**Label:** K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L141)

**Status:** Solved

For two Cauchy sequences the triangle inequality yields

```math
|\rho(x_n,y_n)-\rho(x_m,y_m)|\le\rho(x_n,x_m)+\rho(y_n,y_m).
```

The right side tends to zero as $m,n\to\infty$. Thus the real sequence of distances is Cauchy and has a finite limit. This defines $\sigma$. Its values are nonnegative and symmetric, and its diagonal values vanish. Passing to limits in $\rho(x_n,z_n)\le\rho(x_n,y_n)+\rho(y_n,z_n)$ proves the triangle inequality. Distinct sequences can have limit distance zero, so this gives a pseudometric.

If $\rho(y_n,z_n)\to0$, the triangle inequality through $y_n,y_m$ shows that $z_n$ is Cauchy. Moreover $|\rho(x_n,y_n)-\rho(x_n,z_n)|\le\rho(y_n,z_n)\to0$, proving equality of the two pseudodistances.
