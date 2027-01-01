# 5.11

**Label:** 5.11

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s07-ex01-exercises.tex#L87)

## Solution

**(a)** Write $u=s-1$ and take $F=q$ in Theorem 5.11, with $q=p$ for odd $p$ and $q=4$ otherwise. The numerator $uL_p(1+u,1)$ equals

$$\frac1q\sum_{1\le a\le q,\ p\nmid a}\exp(-u\log_p\langle a\rangle)\sum_{j\ge0}\binom{-u}{j}B_j(q/a)^j.$$

Its constant coefficient is $\phi(q)/q=1-1/p$. The exponential has integral coefficients, and each of its positive-degree coefficients is divisible by $q$, since $v_p((\log_p\langle a\rangle)^k/k!)\ge kv_p(q)-v_p(k!)\ge v_p(q)$. Thus the $j=0$ contribution has integral positive-degree coefficients after division by $q$.

For $j\ge2$ each coefficient after division by $q$ has valuation at least $(j-1)v_p(q)-1-v_p(j!)$ by the Bernoulli denominator bound. For odd $p$ this is nonnegative at $j=2$ and for $j\ge3$ follows from $v_p(j!)\le(j-1)/2$. For $p=2$ use $v_2(j!)\le j-1$. These lower bounds tend to infinity. For $j=1$ the contribution is $u\sum_a a^{-1}\exp(-u\log_p\langle a\rangle)/2$. It is integral for odd $p$. At two both exponential series reduce to one modulo two, and the two odd reciprocals sum to zero modulo two. This proves the desired Laurent expansion.

**(b)** For odd $p$ let $i>0$ be divisible by $p^g(p-1)$. Evaluate the expansion at $u=-i$ and multiply by $-i$. Interpolation gives

$$(1-p^{i-1})B_i\equiv1-1/p\pmod{p^g}.$$

Indeed the regular part contributes a multiple of $i$. Since $v_p(B_i)\ge-1$, the omitted term $p^{i-1}B_i$ has valuation at least $i-2\ge g$, the last inequality following from $i\ge2p^g$. Thus $B_i+1/p-1\equiv0\pmod{p^g}$.
