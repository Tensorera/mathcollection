# 9.7 — The indicator of 7 modulo 20

**Label:** Embedded verification of the residue-class indicator modulo 20

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/ch09-s07-primes-in-arithmetic-progressions.tex#L83)

**Status:** Solved

In the table's indexing, $\chi_{r+4s}(3)=i^r$ and $\chi_{r+4s}(-1)=(-1)^s$ for $0\le r<4$ and $0\le s<2$. Since $7=3^3\pmod{20}$, the coefficient $\chi_{r+4s}(7)^{-1}$ is $i^r$. These are the eight displayed coefficients.

For a unit $n=(-1)^e3^j$ the resulting combination is

$f(n)=(1+(-1)^e)\sum_{r=0}^3 i^{r(j+1)}$.

The geometric sum vanishes unless $j\equiv3\pmod4$, when it is four. The first factor vanishes unless $e=0$, when it is two. Thus $f(7)=8$ and all seven other unit values are zero. Every summand vanishes on nonunits, and periodicity follows term by term. Replacing $7$ by $(-1)^a3^b$ replaces the two exponents by $e-a$ and $j-b$, proving the general assertion for modulus 20 as well.
