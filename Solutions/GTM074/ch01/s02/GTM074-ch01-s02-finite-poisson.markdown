# 2 GAUSS' SUM

**Label:** §2 — Finite Poisson summation with endpoint weights

**Status:** Solved

[Source, lines 85–104](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch01-s02-gauss-sum.tex#L85-L104)

For integers $A<B$ form $F(t)=\sum_{j=A}^{B-1}f(j+t)$ for $0\le t<1$ and extend periodically. Its one-sided limits at zero are $\sum_{j=A}^{B-1}f(j)$ and $\sum_{j=A+1}^{B}f(j)$. Their average is precisely the sum with both endpoints given weight $1/2$. The hypotheses give bounded variation on each period, so the symmetric Fourier sums at zero converge to this average by Dirichlet's theorem. The coefficient of index $v$ is

$$\int_0^1F(t)e^{-2\pi ivt}\,dt=\int_A^B f(x)e^{-2\pi ivx}\,dx,$$

because $e^{2\pi ivj}=1$. Reversing the index in the symmetric sum yields the stated positive exponent. Complex-valued functions follow by applying the argument to their real and imaginary parts.
