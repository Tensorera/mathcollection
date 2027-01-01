# 10.5

**Label:** 10.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch10-s04-ex01-exercises.tex#L45)

## Solution

Use the standard indices $0\le i\le p-2$. The invariant component $\varepsilon_0A$ vanishes because the norm to $\mathbb Q$ is trivial on ideal classes and $p-1$ is invertible on $A$. Thus consider $2\le i\le p-3$ even. Choose odd $j$ with $i+j\equiv1\pmod{p-1}$. If $\varepsilon_iA\ne0$, its $p$-rank is positive. The reflection inequality of Theorem 10.9 gives positive $p$-rank for $\varepsilon_jA$. Herbrand's theorem then implies $p\mid B_{p-j}=B_i$.

The converse is false. Take $p=37$ and $i=32$. The numerator of $B_{32}=-7709321041217/510$ is divisible by 37. We verify directly that the corresponding cyclotomic unit $E_{32}$ is not a 37th power. Use the primitive root $g=2$ modulo 37 and reduce $\zeta_{37}$ to $16=2^4$ modulo 149. The latter has order 37 because $16^{37}=1$ and $16\ne1$ modulo 149. For $g=2$, $\xi_g=\zeta_{37}^{18}(1+\zeta_{37})$. The defining product of $E_{32}$ therefore gives the following reproducible computation. Replacing each exponent by its residue modulo 37 preserves the fourth power of the product modulo 149.

```text
r = 1
for a from 1 through 36:
    b = a^35 mod 37
    w = 16^b mod 149
    u = w^18 * (1+w) mod 149
    r = r * u^(a^32 mod 37) mod 149
```

Successive modular multiplication gives $r=42$ and $r^4\equiv129\ne1\pmod{149}$. Every 37th power in $\mathbb F_{149}^\times$ has fourth power one. Hence $E_{32}$ is not a global 37th power. By Theorem 8.16, any other $E_k$ that is a 37th power would require another irregular index. The Bernoulli recurrence $B_m=-(m+1)^{-1}\sum_{j=0}^{m-1}\binom{m+1}{j}B_j$ modulo 37 for $1\le m\le34$, starting at $B_0=1$, gives the unique even zero at $m=32$ among $2,4,\ldots,34$. All divisions here are by units. Thus Theorem 8.14 gives $37\nmid h^+$, so every even component of $A$ vanishes, including $\varepsilon_{32}A$.
