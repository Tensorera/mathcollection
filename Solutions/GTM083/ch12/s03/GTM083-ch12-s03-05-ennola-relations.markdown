# 12.5

**Label:** 12.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch12-s03-ex01-exercises.tex#L63)

## Solution

Indices below are taken modulo 105, with zero excluded. For $p\in\{3,5,7\}$ put

$$R_p(x)=a_{px}-\sum_{j=0}^{p-1}a_{x+105j/p},\qquad px\not\equiv0\pmod{105}.$$

**(a)** The punctured ordinary distribution is presented by its nonzero arguments and the relations expressing a value as the sum over a multiplication fiber. If a multiplication index is $uv$, first sum over the $u$-preimages and then over their $v$-preimages. This partitions the full $uv$-fiber, and no intermediate argument is zero because the target is nonzero. Factoring every divisor of 105 into primes therefore generates all distribution relations from the $R_p(x)$. The even quotient adds exactly $a_x=a_{-x}$. These are the claimed generators of the relation subgroup.

**(b)** On the free generators define $w(a_x)=1$ in $\mathbb F_2$ when $3\nmid x$ and zero otherwise. Evenness preserves this weight. For $R_3(x)$ the three right-hand indices run through all residues modulo three, so precisely two contribute, and the left side contributes zero. For $R_5(x)$ and $R_7(x)$ all right-hand indices have the residue of $x$ modulo three, and the left-hand index has the same divisibility by three. The total count is therefore either zero or $p+1$, which is even. Thus $w$ descends to the quotient.

**(c)** In the displayed $r$, the six indices $1,2,17,43,44,46$ and the three indices $25,40,28$ are prime to three. The remaining indices $3,9,36$ are divisible by three. Consequently $w(r)=9\bmod2=1$, so $r\ne0$.

**(d)** An explicit certificate, using $a_x=a_{105-x}$ to reduce indices, is

$$\begin{aligned}2r={}&-R_3(2)+R_3(3)+R_3(4)-2R_3(5)+R_3(6)\\&-R_3(7)-R_3(9)+R_3(13)\\&-R_5(1)-R_5(4)+R_5(5)-2R_5(6)\\&-R_7(1)-R_7(2)+R_7(3).\end{aligned}$$

Indeed, on expanding these finite sums and replacing each index by the smaller of its two positive representatives up to sign, the coefficients are $-2$ at 3, $2$ at $1,2,9,17,25,28,36,40,43,44,46$, and zero elsewhere. Every summand on the right is a defining relation. Hence $2r=0$ while (c) shows that $r$ has exact order two.
