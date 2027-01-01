# 7.2. Is every torsion-free abelian group a direct sum of rank 1 groups?

**Label:** 7.2. Is every torsion-free abelian group a direct sum of rank 1 groups?

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch03-s07-ss02-rank-of-an-abelian-group.tex#L24)

**Status:** Solved

No. In $\mathbf Q^2$ with standard vectors $e_1,e_2$ take

```math
G=\mathbf Z[1/2]e_1+\mathbf Z[1/3]e_2+\mathbf Z[1/5](e_1+e_2).
```

Here $\mathbf Z[1/p]$ denotes rationals whose reduced denominators are powers of $p$. The subgroup $G$ is torsion-free and has rank two because it contains $e_1,e_2$ and lies in the two-dimensional rational vector space.

For a prime $p$, set $D_p=\bigcap_{k\ge1}p^kG$. Every endomorphism preserves $D_p$, since it preserves each $p^kG$. In a subgroup of the rationals whose denominators avoid $p$, the only element divisible within that subgroup by every power of $p$ is zero. Indeed a fixed nonzero rational has only finite $p$-divisibility in its numerator.

The second coordinate of any member of $G$ has denominator involving only $3,5$, so $D_2\subseteq\mathbf Q e_1$, and $e_1\in D_2$. The first coordinate has denominator involving only $2,5$, giving $D_3\subseteq\mathbf Q e_2$ and $e_2\in D_3$. The difference of the two coordinates has denominator involving only $2,3$, giving $D_5\subseteq\mathbf Q(e_1+e_2)$ and $e_1+e_2\in D_5$.

Any endomorphism $f$ therefore satisfies $f(e_1)=a e_1$, $f(e_2)=b e_2$ and $f(e_1+e_2)=c(e_1+e_2)$ for rationals $a,b,c$. Additivity forces $a=b=c$. For each $g\in G$ a positive integer multiple of $g$ lies in $\mathbf Ze_1+\mathbf Ze_2$, so additivity and cancellation in $\mathbf Q^2$ force $f(g)=ag$. Thus any idempotent endomorphism has $a^2=a$ and is zero or the identity.

A decomposition into two nonzero summands would give a projection that is neither zero nor the identity, a contradiction. This rank-two group is therefore indecomposable and cannot be a direct sum of rank-one groups.
