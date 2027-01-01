# 16.4.3(1) (alternative for q ≤ p)

**Label:** 16.4.3(1) (alternative for q ≤ p)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L115)

Choose $1<r<\infty$ with $q\leq r\leq p$, possible under the stated conditions $p>1$, $q<\infty$, $q\leq p$. The periodic Hilbert transform with symbol $-i\operatorname{sgn}(n)$ is bounded on $L^r$, hence maps $L^p$ boundedly into $L^q$ by normalized measure inclusions.

Its kernel is not a finite measure. Indeed $t_N(x)=\sum_{n=1}^N\sin(nx)/n$ has uniformly bounded supremum norm. For $0<x\leq\pi$, split at $\lfloor1/x\rfloor$. The first part is bounded by one using $|\sin(nx)|\leq nx$, and summation by parts bounds the tail by $1/((\lfloor1/x\rfloor+1)\sin(x/2))\leq\pi$. Oddness handles the other half-circle. Yet the Hilbert transform of $t_N$ at zero is $-\sum_{n=1}^N1/n$, impossible for convolution by a fixed finite measure on $C$.
