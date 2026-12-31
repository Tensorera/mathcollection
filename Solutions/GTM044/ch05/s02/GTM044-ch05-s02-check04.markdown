# Chapter V, §2 — Arithmetic of valuation expansions

**Label:** §2, arithmetic of power series representations

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch05-s02-valuation-rings.tex#L236)

**Status:** Solved

Let $r\in\mathfrak m$ and assume the coefficients belong to the coefficient field $\mathbb C\subseteq R$, as in the following theorem. Write $x=\sum_i c_ir^i$ and $y=\sum_jd_jr^j$. Modulo $\mathfrak m^N$, every term of exponent at least $N$ vanishes. Thus both expansions can be replaced by their finite truncations modulo $\mathfrak m^N$. Polynomial arithmetic in that quotient proves the coefficientwise sum and difference formulas and the Cauchy product formula with coefficient $\sum_{i+j=k}c_id_j$ at exponent $k$. Since the congruences hold for every $N$ and $\bigcap_N\mathfrak m^N=0$, the resulting expansions represent $x+y,x-y,xy$ respectively.

For $y\ne0$ factor off the first nonzero term to write $y=r^j d_j(1+h)$, with $d_j\ne0$ and $h$ represented by a series of positive order. The partial sums of $\sum_{k\ge0}(-h)^k$ have product with $1+h$ equal to $1-(-h)^{k+1}$ at truncation $k$. The remainder tends to zero in the valuation topology. This series therefore represents $(1+h)^{-1}$. Multiplication by $x r^{-j}d_j^{-1}$ gives exactly formal division and represents $x/y$ in $K$.

A quotient may require negative exponents, for example $1/r$. Thus the quotient assertion is naturally a Laurent-series assertion unless the quotient has nonnegative order. The argument uses the positive order of the expansion variable and the unit property of nonzero coefficient-field elements.
