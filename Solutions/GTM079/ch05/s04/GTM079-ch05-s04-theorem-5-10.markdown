# Theorem 5.10

**Label:** Theorem 5.10

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s04-topological-transitivity.tex#L74-L84)

If a forward orbit is dense, the bilateral orbit containing it is dense. Since the homeomorphism is onto, Theorem 5.9(iii) with the same nonempty open set in both positions gives a positive return of every nonempty open set. Hence every point is non-wandering.

Conversely suppose $T$ is topologically transitive and $\Omega(T)=X$. For nonempty open $U,V$ choose $N\in\mathbb Z$ with $W=T^NU\cap V\ne\varnothing$ by Theorem 5.8. If $N<0$, then $k=-N$ already gives $T^{-k}U\cap V\ne\varnothing$. Otherwise take a point of $W$ and apply Theorem 5.7 to obtain $n\ge N+1$ and $z\in W$ with $T^nz\in W$. We have $z\in V$ and $T^nz\in T^NU$, so $T^{n-N}z\in U$. The positive time $k=n-N$ satisfies Theorem 5.9(iii), proving one-sided transitivity.
