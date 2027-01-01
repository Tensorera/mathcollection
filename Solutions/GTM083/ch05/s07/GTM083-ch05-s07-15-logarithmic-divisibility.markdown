# 5.15

**Label:** 5.15

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s07-ex01-exercises.tex#L115)

## Solution

**(a)** Remove the power of $p$ from $r$, since $\log_p p=0$. For odd $p$ the remaining unit has $(p-1)$st power in $1+p\mathbb Z_p$, whose logarithm belongs to $p\mathbb Z_p$. Divide by $p-1$. At two multiply the odd unit by a sign to put it in $1+4\mathbb Z_2$, giving the stronger divisibility by four.

**(b)** Assume $\alpha\ne0$ and first let $p$ be odd. Set $k=v_\pi(\alpha)$ and $u=\alpha^{p-1}/p^k$, a local unit. Choose $b\in\mathbb Z$ prime to $p$ representing its residue modulo $\pi$. Then $u/b\equiv1+j\pi\pmod{\pi^2}$ for some integer $j$, because the residue field is $\mathbb F_p$. Since $\zeta_p^j\equiv1+j\pi\pmod{\pi^2}$, take $r=p^kb$, $s=\zeta_p^j$, $t=u/(bs)$. At $p=2$ the field is rational and one can take $r=\alpha,s=t=1$.

**(c)** Apply logarithms to (b). The root of unity contributes zero, and $\log_p r$ belongs to $\pi^2\mathcal O$ by (a), including its stronger assertion at two. For $t=1+y$ with $v_\pi(y)\ge2$, the logarithm series has each term of valuation at least $2j-(p-1)v_p(j)\ge2$. Hence $(p-1)\log_p\alpha\equiv0\pmod{\pi^2}$, and $p-1$ is a unit.

## Source note

The logarithm in (c) requires $\alpha\ne0$. All congruences here are local at the prime over $p$.
