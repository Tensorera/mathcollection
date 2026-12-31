# 10.1.15. Example. The torsion subgroup of the Cartesian product

**Label:** 10.1.15. Example. The torsion subgroup of the Cartesian product

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch03-s10-periodic-abelian-groups.tex#L134)

**Status:** Solved

Let $T$ be the torsion subgroup of $G=\prod_{n\ge1}\mathbf Z_{p^n}$. If a tuple is killed by $p^r u$ with $p\nmid u$, then it is killed by $p^r$ because multiplication by $u$ is invertible in every coordinate. Thus $T$ is a $p$-group. A nonzero tuple has a nonzero coordinate $n$, where multiplication by $p^n$ is zero. It cannot have infinite height.

The countable product of finite sets has cardinal at most the continuum, while the product of the order-$p$ subgroups in every coordinate lies in $T$ and has cardinal $p^{\aleph_0}=2^{\aleph_0}$. This gives equality.

Suppose $T$ were a direct sum of finite cyclic $p$-groups. A countable direct sum of finite groups is countable, so there would be uncountably many nontrivial summands. Grouping them by their countably many possible orders gives an infinite family of one fixed order $p^k$. Let $A$ be its direct sum, a direct summand killed by $p^k$.

Projection onto the first $2k$ coordinates has finite image and $A$ is infinite, so its restriction to $A$ has a nonzero kernel element $f$. For $n>2k$, the equation $p^kf(n)=0$ implies that $f(n)$ is a multiple of $p^{n-k}$ in $\mathbf Z_{p^n}$, hence a multiple of $p^{k+1}$. Choose coordinate roots $g(n)$ with $p^{k+1}g(n)=f(n)$, taking zero in the first $2k$ coordinates. Then $p^{2k+1}g=p^kf=0$, proving $g\in T$. Projection to the direct summand $A$ gives $f=p^{k+1}\pi_A(g)=0$, a contradiction. Thus $T$ is an uncountable group of the stated kind without a cyclic direct-sum decomposition.
