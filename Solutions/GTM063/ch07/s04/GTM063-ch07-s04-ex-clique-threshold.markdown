# GTM063 · 7.4 · §4 — Stirling verification of (6)

- **Label:** §4 — Stirling verification of (6)
- **Statement:** [Definition of the threshold](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch07-s04-almost-determined-variables-the-use-of-the-variance.tex#L203) and [verification and equation (6)](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch07-s04-almost-determined-variables-the-use-of-the-variance.tex#L211)
- **Status:** Solved

Take fixed $0<p<1$, $b=1/p>1$, and interpret the real binomial coefficient using gamma functions. Write $F(x)=\log\binom nx-\tfrac12x(x-1)\log b$. This is strictly concave on $[0,n]$ because $\log\Gamma$ is convex and the subtracted quadratic is strictly convex. We have $F(0)=0$, $F(1)=\log n>0$ and $F(n)<0$ for $n>1$. Thus there is a unique positive root $d$ in this interval.

Uniformly for $x$ between positive constant multiples of $\log n$, Stirling's formula gives $\log\binom nx=x\log n-x\log x+x+O(\log x+x^2/n)$. At $x=c\log n$ the leading term of $F(x)$ is $(c-c^2\log b/2)(\log n)^2$. Choosing constants on either side of $2/\log b$ shows $d=\Theta(\log n)$. Substitute this into the expansion and divide $F(d)=0$ by $d$ to obtain

```math
\frac d2\log b=\log n-\log d+1+\tfrac12\log b+O((\log d)/d+d/n).
```

The right side is $\log n+O(\log\log n)$, proving (6). Since $\log d\to\infty$, it is also strictly below $\log n$ for sufficiently large $n$, giving $b^{d/2}<n$. This last inequality is asymptotic, as appropriate to the surrounding random-graph argument.
