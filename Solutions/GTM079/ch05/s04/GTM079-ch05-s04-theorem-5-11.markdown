# Theorem 5.11

**Label:** Theorem 5.11

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s05-remarks.tex#L8-L24)

Write $A$ additively as the action of $M\in GL(n,\mathbb Z)$ on $\mathbb R^n/\mathbb Z^n$. For each $q\ge1$ the finite subgroup $Y_q=(q^{-1}\mathbb Z^n)/\mathbb Z^n$ is preserved by both $M$ and its integer inverse. Hence $A$ permutes $Y_q$, making all its points periodic. Their union is exactly the points with rational coordinates, equivalently those whose multiplicative coordinates are roots of unity. The union is dense by density of rational vectors. This direction requires no ergodicity.

Now suppose $A$ is ergodic. If $M^k-I$ were singular for some positive $k$, there would be a nonzero integer vector $v$ with $(M^t)^kv=v$. The finite orbit of the character indexed by $v$ would have an invariant sum, nonconstant by linear independence of the distinct nontrivial characters. This contradicts ergodicity. Thus $M^k-I$ is nonsingular for all $k>0$. For a point of period dividing $k$ choose a real lift $x$. Then $(M^k-I)x=p\in\mathbb Z^n$. The adjugate formula makes the inverse matrix rational, so $x$ has rational entries. This proves the reverse inclusion.
