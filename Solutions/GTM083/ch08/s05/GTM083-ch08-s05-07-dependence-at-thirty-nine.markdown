# 8.7

**Label:** 8.7

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch08-s05-ex01-exercises.tex#L65)

## Solution

Put $z=\zeta_{39}$ and $w=z^3$. For $r\in(\mathbb Z/13)^\times$, multiply $1-z^a$ over the three lifts $a$ of $r$ modulo 39. The result is $1-w^r$. The unique lift divisible by three contributes $1-w^{r/3}$, where division is modulo 13. Thus

$$\prod_{a\equiv r\ (13),\ (a,39)=1}(1-z^a)=\frac{1-w^r}{1-w^{r/3}}.$$

Multiplication by three has order three modulo 13. Multiplying over either orbit $\{1,3,9\}$ or $\{2,6,5\}$ telescopes to one. The corresponding unit lifts are $A=\{1,14,16,29,22,35\}$ and $B=\{2,28,19,32,5,31\}$. Divide the two product identities and take absolute values. Replacing an exponent by its negative preserves the absolute value, and both lists have six entries. After dividing each factor by $|1-z|$ and using $|\xi_1|=1$, the resulting relation is

$$|\xi_{14}\xi_{16}\xi_{10}\xi_{17}\xi_4|=|\xi_2\xi_{11}\xi_{19}\xi_7\xi_5\xi_8|.$$

All these units are real. Squaring gives a multiplicative relation with exponent $+2$ on the left and $-2$ on the right, independent of sign conventions. The two lists are disjoint, so the relation is nontrivial.
