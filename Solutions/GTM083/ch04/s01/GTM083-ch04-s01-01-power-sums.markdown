# 4.1

**Label:** 4.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch04-s01-ex01-exercises.tex#L5)

## Solution

Subtract the generating functions for the Bernoulli polynomials at $x+1$ and $x$. The difference is $te^{xt}(e^t-1)/(e^t-1)=te^{xt}$. Comparing coefficients of $t^{n+1}/(n+1)!$ gives $B_{n+1}(x+1)-B_{n+1}(x)=(n+1)x^n$. Summing over $x=0,\ldots,k-1$ telescopes, giving

$$\sum_{a=0}^{k-1}a^n=\frac{B_{n+1}(k)-B_{n+1}(0)}{n+1}.$$

For $n=0$ the constant polynomial $x^0$ takes value one also at zero. For $k=0$ the sum is empty and both sides vanish.
