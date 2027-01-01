# 5.4

**Label:** 5.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s07-ex01-exercises.tex#L26)

## Solution

Assume $\chi\ne1$ and take $F$ divisible by the conductor and by $q$, where $q=p$ for odd $p$ and $q=4$ for $p=2$. Put $u=s-1$ in Theorem 5.11. The constant term of the numerator of $uL_p(1+u,\chi)$ is zero by the character sum over units modulo $F$. We need its linear coefficient.

The linear coefficient of $\langle a\rangle^{-u}$ is $-\log_p\langle a\rangle$. For $j\ge1$, $\binom{-u}{j}=(-1)^ju(u+1)\cdots(u+j-1)/j!$ has constant coefficient zero and linear coefficient $(-1)^j/j$. Coefficient extraction is valid since the terms have coefficientwise valuations bounded below by $jv_p(F)-v_p(j!)-1$, tending to infinity by the Bernoulli denominator bound and Legendre's formula. Thus

$$L_p(1,\chi)=\frac1F\sum_{1\le a\le F,\ p\nmid a}\chi(a)\left(-\log_p\langle a\rangle+\sum_{j\ge1}\frac{B_j}{j}(-F/a)^j\right).$$

## Source note

For the trivial character there is a pole at one. In that case the displayed right side gives the constant Laurent coefficient instead.
