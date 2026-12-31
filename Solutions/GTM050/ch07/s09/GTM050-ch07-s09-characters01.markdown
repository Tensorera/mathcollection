# 7.9 — Multiplication of the additional character signs

**Label:** Embedded verification of character multiplication

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/ch07-s09-genera.tex#L37)

**Status:** Solved

For odd $n$, set $e(n)=(n-1)/2\pmod2$ and $f(n)=(n^2-1)/8\pmod2$. The three additional signs of Table 7.9.1, in row order, are $(-1)^{e(n)}$, $(-1)^{f(n)}$, and $(-1)^{e(n)+f(n)}$.

For odd $a,b$, $e(ab)-e(a)-e(b)=(a-1)(b-1)/2$ is even. Likewise $f(ab)-f(a)-f(b)=(a^2-1)(b^2-1)/8$ is even because both factors in the numerator are divisible by 8. Thus every displayed sign is multiplicative. Together with multiplicativity of the Legendre symbols at odd prime factors, this proves componentwise multiplication of the character lists.

In the $D=-165$ example the character of $(2,*)$ contains four negative signs, one for each of $3,5,11,2$. The grouped dashes in the converted text should be read as four signs.
