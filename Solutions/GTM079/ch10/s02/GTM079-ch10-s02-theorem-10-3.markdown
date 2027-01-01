# Theorem 10.3

**Label:** Theorem 10.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s02-the-subadditive-ergodic-theorem-and-the-multiplicative-ergodic-theorem.tex#L148-L160)

Use $s(x)$ for the number of summands and $v$ for the vector throughout the two displayed limits. For $A_n(x)=A(T^{n-1}x)\cdots A(x)$, invertibility gives

$$\|A_n(x)v\|\geq\|v\|\exp\left(-\sum_{j=0}^{n-1}\log^+\|A(T^jx)^{-1}\|\right).$$

Birkhoff's theorem makes the normalized sum finite almost everywhere. The analogous upper bound uses $\log^+\|A\|$. Thus all forward exponents are finite, proving the assertion about the smallest exponent. Apply Theorem 10.2 also to $T^{-1}$ with cocycle $A(T^{-1}x)^{-1}$ to get backward filtration and exponents. Its $n$-step product is exactly the inverse product in the statement.

The forward and backward singular-value exponent lists are negatives in reverse order. Indeed at $x$ the backward product is $A_n(T^{-n}x)^{-1}$, whose singular values are the inverse of those of $A_n(T^{-n}x)$ in reverse order. Invariance of the base measure gives the corresponding convergence in measure to the negatives of the invariant forward rates, identifying the almost-everywhere backward limits.

On the common invariant conull set (intersect all integer translates), write $a_i=\lambda^{(i)}$, $F_i$ for the forward space of rates $\le a_i$ and $G_i$ for the backward space of rates $\le -a_i$. Put $F_0=G_{s+1}=0$. Both flags are measurable by the projection construction in Theorem 10.2. Their dimensions are the sums of forward multiplicities through $i$ and from $i$ onwards, respectively. The cocycle identities give equivariance for each flag in its own time direction, with equality by invertibility and invariant dimensions. Thus both are carried onto their counterparts at $Tx$ by $A(x)$.

Write $D_n(x)=A_n(T^{-n}x)^{-1}$. For each $i<s$ and positive integer $r$ consider the measurable set where $a_{i+1}-a_i>2/r$. It is covered by the increasing sets on which
$$
\|D_n(x)|_{G_{i+1}(x)}\|\le e^{n(-a_{i+1}(x)+1/r)}\qquad(n\ge N)
$$
as $N$ increases. Indeed at each point one can bound the norm using the images of a fixed orthonormal basis of that space, absorbing the dimension factor for large $n$. Measurability follows by composing with the orthogonal projection. By recurrence almost every point of each such set returns to it infinitely often. Impose all these countably many conclusions and take all integer translates again to obtain $C$.

If a unit $v$ belonged to $F_i(x)\cap G_{i+1}(x)$, choose $r,N$ as above. At arbitrarily large return times $n$, equivariance and invariance of the exponents give
$$
1=\|D_n(T^nx)A_n(x)v\|
\le e^{n(-a_{i+1}+1/r)}e^{n(a_i+1/r)},
$$
an impossibility. Hence $F_i\oplus G_{i+1}=\mathbb R^k$ by dimensions, also at the endpoints. Decomposing $F_i$ along $F_{i-1}\oplus G_i$ gives $F_i=F_{i-1}\oplus W^{(i)}$ with $W^{(i)}=F_i\cap G_i$. These intersections are equivariant and their nonzero vectors belong to neither $F_{i-1}$ nor $G_{i+1}$, giving both exact limits and the claimed direct sum.
