# 16.1.2(5) (strict inclusion for interior exponents)

**Label:** 16.1.2(5) (strict inclusion for interior exponents)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s01-preliminaries.tex#L58)

The periodic conjugate-function theorem gives a bounded operator on every $L^p$, $1<p<\infty$, with symbol $-i\operatorname{sgn}(n)$ and value zero at frequency zero. Suppose this symbol were $\widehat\mu$ for a finite measure. The polynomials $t_N(x)=\sum_{n=1}^N\sin(nx)/n$ have uniformly bounded supremum norms. Indeed for $0<x\leq\pi$ the terms through $\lfloor1/x\rfloor$ contribute at most one in absolute value. Partial sums of the remaining sines over any interval are bounded by $1/\sin(x/2)$, so summation by parts bounds the tail by $1/((\lfloor1/x\rfloor+1)\sin(x/2))\leq\pi$. Oddness covers the other half-circle.

But $(\mu*t_N)(0)=-\sum_{n=1}^N1/n$, contradicting $|(\mu*t_N)(0)|\leq\|\mu\|_M\|t_N\|_\infty$. Thus the measure symbols form a proper subset for each indicated exponent.
