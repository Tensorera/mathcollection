# 9.6

**Label:** 9.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch09-s03-ex01-exercises.tex#L111)

## Solution

The condition $f(0)=1$ gives a formal inverse by Exercise 7.1. Write $E=1-fg\in X^nR[[X]]$. Direct multiplication gives

$$1-f(2g-fg^2)=1-2fg+f^2g^2=(1-fg)^2=E^2\in X^{2n}R[[X]].$$

Multiplication by $f^{-1}$ proves $2g-fg^2\equiv f^{-1}\pmod{X^{2n}}$. The argument uses no division by two and works in every characteristic.

Starting with $g=1$ modulo $X$, iterate and truncate at the doubled precision after each step. For the indicated application use $f=\sum_{j=0}^{p-3}X^j/(j+1)!$ over $\mathbb F_p$. All denominators are invertible, and the reciprocal modulo $X^{p-2}$ has coefficients $B_j/j!$ by the defining Bernoulli generating identity. Since each $j!$ in the range is invertible, the zero coefficients at even indices $2\le j\le p-3$ give exactly the irregular indices.
