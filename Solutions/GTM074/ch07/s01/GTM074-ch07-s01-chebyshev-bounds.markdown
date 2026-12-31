# 7 THE DISTRIBUTION OF THE PRIMES

**Label:** §7 — Deriving the prime-counting bounds by dyadic iteration

**Status:** Solved

[Source, lines 87–105](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch07-the-distribution-of-the-primes.tex#L87-L105)

With $T(x)=\log(\lfloor x\rfloor!)$, Stirling's formula gives $D(x)=T(x)-2T(x/2)=x\log2+O(\log x)$. The coefficients $\lfloor x/m\rfloor-2\lfloor x/(2m)\rfloor$ are 0 or 1 and equal 1 for $x/2<m\le x$. Thus

$$\log(x/2)(\pi(x)-\pi(x/2))\le D(x)\le\pi(x)\log x.$$

The right inequality proves the lower bound. From the left, $\pi(y)-\pi(y/2)\le Cy/\log y$ for $y\ge4$. Iterate over $y=x/2^j\ge\sqrt x$. On this range $1/\log y\le2/\log x$, so the sum of the differences is at most $4Cx/\log x$. The remaining count is at most $\sqrt x$, absorbed by increasing the constant. This yields $\pi(x)\asymp x/\log x$.
