# 15.5.5 (perfect squares and (15.5.7))

**Label:** 15.5.5 (perfect squares and (15.5.7))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s05-sets-of-type-p-q-and-of-type-lambda-p.tex#L184-L189)

Let $E$ be the nonnegative squares. The number of pairs $a,b\geq0$ with $a^2+b^2\leq N$ is at most $(\lfloor\sqrt N\rfloor+1)^2$, proving (15.5.7) for $s=2$.

We show that the second moment of the representation counts is too large. For positive integers $u,v$ with $\gcd(u,v)=1$ and $u>v$, choose integers $a,b$ with $1\leq a,b\leq M/(4u)$ and $a>b$. Set

```math
x=au+bv,\quad z=au-bv,\quad w=bu+av,\quad y=bu-av.
```

Then $x^2-z^2=4abuv=w^2-y^2$, so $x^2+y^2=z^2+w^2$. To avoid any multiplicity from signs, count the signed integer quadruples first. The transformation is injective on these parameters because $(x+z)/(w-y)=u/v$ determines the coprime pair, after which $a,b$ are determined by $x+z$ and $w+y$. All absolute values are at most $M$, and each quadruple of absolute values comes from at most sixteen signed ones.

For each $u\leq M/16$ there are $\varphi(u)$ choices of $v$ when $u\geq2$, and at least $cM^2/u^2$ choices of $a>b$ for an absolute $c>0$. Hence $\sum_{n\leq2M^2}r_2(n,E)^2\geq c'M^2\sum_{2\leq u\leq M/16}\varphi(u)/u^2$. This last sum is unbounded, since $\sum_{u\leq X}\varphi(u)\gg X^2$ by counting coprime pairs. Indeed the proportion of pairs with a common divisor greater than one is at most $\sum_{d\geq2}d^{-2}<1$, and partial summation gives divergence of the weighted sum. Removing zero coordinates if only positive squares are used costs $O(M^2)$ quadruples, since one zero leaves at most two free coordinates and then at most two choices for the last. Thus (a) fails and the squares are not $\Lambda(4)$.
