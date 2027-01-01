# §43 The Distribution of Prime Ideals of Degree 1, in Particular the Rational Primes in Arithmetic Progressions

**Label:** §43, differentiability of L(s, χ) at s = 1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM077/chapters/ch06-s43-the-distribution-of-prime-ideals-of-degree-1-in-particular-the-rational-primes.tex#L246-L254)

Let $\chi$ be a nonprincipal Dirichlet character modulo $m$. Multiplying the reduced classes by a unit $b$ with $\chi(b)\ne1$ permutes them. Hence the sum of $\chi$ over a period equals $\chi(b)$ times itself and is zero. The partial sums $A(N)=\sum_{n\le N}\chi(n)$ are therefore bounded by $m$.

For real $s\in[1/2,3/2]$, the functions $x^{-s}$ and $(\log x)x^{-s}$ are nonnegative and decreasing for $x>e^2$. Both tend uniformly to zero there as $x\to\infty$, by comparison with $x^{-1/2}$ and $(\log x)x^{-1/2}$. Summation by parts bounds any tail beginning at $N>e^2$ of either weighted character sum by $2m$ times the initial weight. Thus both the original series and its formal derivative converge uniformly on that interval.

The theorem on differentiation of uniformly convergent derivative series now gives $L'(1,\chi)=-\sum_{n\ge1}\chi(n)(\log n)/n$. If $L(1,\chi)=0$, differentiability gives $L(s,\chi)=(s-1)L'(1,\chi)+o(|s-1|)$, which is the bound and quotient limit required in the text. The nonprincipal hypothesis is essential because the principal series has a pole.
