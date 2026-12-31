# A.1 — Exercise 6.

**Label:** 6.

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/back01-s01-ex01-exercises.tex#L41)

**Status:** Solved

Let $C=\prod_i c_i$ and $C_i=C/c_i$. Pairwise coprimality gives $\gcd(C_i,c_i)=1$. Choose $u_i$ by the Euclidean algorithm with $C_i u_i\equiv1\pmod{c_i}$. For $j\ne i$ the product $C_i u_i$ is divisible by $c_j$. Thus

$x=\sum_{i=1}^n a_i C_i u_i$

reduces to $a_j$ modulo every $c_j$. The difference of two solutions is divisible by all pairwise coprime $c_j$, hence by $C$, so the solution is unique modulo $C$.
