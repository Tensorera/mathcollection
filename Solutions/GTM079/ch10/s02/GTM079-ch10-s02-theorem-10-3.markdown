# Theorem 10.3

**Label:** Theorem 10.3

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s02-the-subadditive-ergodic-theorem-and-the-multiplicative-ergodic-theorem.tex#L148-L160)

Use $s(x)$ for the number of summands and $v$ for the vector throughout the two displayed limits. For $A_n(x)=A(T^{n-1}x)\cdots A(x)$, invertibility gives

$$\|A_n(x)v\|\geq\|v\|\exp\left(-\sum_{j=0}^{n-1}\log^+\|A(T^jx)^{-1}\|\right).$$

Birkhoff's theorem makes the normalized sum finite almost everywhere. The analogous upper bound uses $\log^+\|A\|$. Thus all forward exponents are finite, proving the assertion about the smallest exponent. Apply Theorem 10.2 also to $T^{-1}$ with cocycle $A(T^{-1}x)^{-1}$ to get backward filtration and exponents. Its $n$-step product is exactly the inverse product in the statement.

The forward and backward singular-value exponent lists are negatives in reverse order. Indeed at $x$ the backward product is $A_n(T^{-n}x)^{-1}$, whose singular values are the inverse of those of $A_n(T^{-n}x)$ in reverse order. Invariance of the base measure gives the corresponding convergence in measure to the negatives of the invariant forward rates, identifying the almost-everywhere backward limits.

The further step required for a full proof is the transversality of the two limiting flags. Given that step, intersect the forward space of rates at most $\lambda^{(i)}$ with the backward space of rates at most $-\lambda^{(i)}$. The intersections $W^{(i)}$ then have the prescribed multiplicities and form the direct sum. A nonzero vector in the intersection cannot lie in the preceding strict layer of either flag by transversality. This gives both exact rates. The cocycle identity and invertibility carry each intersection bijectively to the corresponding intersection at $Tx$. Taking all integer translates of the conull regular set gives an invariant conull $C$. A proof of transversality for arbitrary measurable cocycles is not supplied here.
