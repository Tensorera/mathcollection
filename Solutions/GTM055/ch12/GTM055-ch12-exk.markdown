# Chapter 12 · K.

**Label:** K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L146)

**Status:** Solved

Associativity gives $(xy)(y^{-1}x^{-1})=(y^{-1}x^{-1})(xy)=1$ and $(x^{-1})^{-1}=x$. Thus the invertible elements form a group, and induction gives $(x^n)^{-1}=(x^{-1})^n$. For $a=1-x$ with $\|a\|<1$, the geometric series $s=\sum_{j=0}^\infty a^j$ converges by completeness and submultiplicativity. Multiplying finite sums on either side by $1-a$ gives $1-a^{N+1}\to1$. Hence $s=x^{-1}$.

If $bx=1$, then $\|1-by\|\le\|b\|\|x-y\|$, so for sufficiently close $y$ the element $by$ is invertible and $(by)^{-1}b$ is a left inverse of $y$. If $xb=1$, the analogous right inverse is $b(yb)^{-1}$. Both one-sided invertibility sets are open. Their intersection is the invertible group, since any left and right inverses coincide.

Let $A$ be a subset of the group with $\|x^{-1}\|\le M$ on $A$, choosing $M>0$. For $x\in A$ and $\|y-x\|<1/(2M)$, factor $y=x(1+x^{-1}(y-x))$. The geometric series gives $\|y^{-1}\|\le2M$ under the chapter's norm-one unit convention. More generally the same bound follows by writing the inverse series multiplied by $x^{-1}$ and summing $M\sum_{j\ge0}2^{-j}$. On the union of these open balls inversion is thus bounded by $2M$. For two points $y,z$ there the identity $y^{-1}-z^{-1}=y^{-1}(z-y)z^{-1}$ yields $\|y^{-1}-z^{-1}\|\le4M^2\|y-z\|$. This is uniform continuity on an open neighborhood of $A$, and taking singletons gives continuity everywhere.

Finally for commuting $x_i$ an invertible product $p$ can be written $x_i b_i=b_ix_i$ with $b_i$ the product of the other factors. The elements $b_ip^{-1}$ and $p^{-1}b_i$ are respectively right and left inverses of $x_i$, hence coincide. The converse follows by repeated use of the product inverse formula.
