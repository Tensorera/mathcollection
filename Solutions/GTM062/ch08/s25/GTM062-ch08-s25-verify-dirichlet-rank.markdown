# 25.1.12. Theorem. Rank and Dirichlet's theorem.

**Label:** 25.1.12. Theorem. Rank and Dirichlet's theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s25-on-algebraic-integers.tex#L215)

**Status:** Solved

The preceding proof shows that $A=\tau(k_0^*)$ is free abelian of rank $m$, the real dimension of its span. Thus $m\le s+t$. Here is also a proof of the sharper rank stated at the end of the source.

For $x\in k$ let $N(x)$ be the determinant of multiplication by $x$ on $k$. The block computation of Lemma 25.1.7, applied to determinants, gives $N(x)=\prod_\sigma\sigma(x)$. For nonzero $x\in k_0$ this is a nonzero integer, and for a unit its absolute value is one because $N(x)N(x^{-1})=1$. Write $r=s+t$ and take weights $w_i=1$ for real embeddings and $w_i=2$ for complex representatives. Then $A$ lies in the hyperplane

```math
H=\{y\in\mathbf R^r:\sum_i w_i y_i=0\}.
```

It remains to show $A$ spans $H$. The lattice $\Lambda=k_0\sigma$ has full rank in $\mathbf R^n$ by Lemma 25.1.10. Denote the volume of a fundamental parallelepiped by $D$. For each $y\in H$ consider the symmetric rectangular box with half-length $Ce^{y_i}$ in the real coordinate at a real embedding and in both real coordinates at a complex representative. Its volume is $(2C)^n$ because $\sum_iw_i y_i=0$. Choose $C>1$ with $C^n>D$. The half-sized box has volume greater than $D$, so two distinct points in it differ by a lattice vector. Indeed, partition the box by lattice translates of a half-open fundamental parallelepiped and translate the pieces back. Their total volume exceeds $D$, forcing overlap. Their difference is a nonzero lattice point in the original box.

Thus there is $0\ne x\in k_0$ with $|\sigma_i(x)|\le Be^{y_i}$ for every selected embedding, where $B=\sqrt2 C$. Write $z_i=\ln|\sigma_i(x)|-y_i$. Then $z_i\le\ln B$ and

```math
0\le\sum_iw_i z_i=\ln|N(x)|\le n\ln B.
```

The upper bounds on the other coordinates imply $z_i\ge-(n-w_i)\ln B/w_i$. Hence $\tau(x)-y$ is uniformly bounded independently of $y$, and $1\le|N(x)|\le B^n$.

There are only finitely many principal ideals $xk_0$ arising this way. In an integral basis multiplication by $x$ is an integral matrix of nonzero determinant $N(x)$, so its image has additive index $|N(x)|$ by integer diagonal reduction. A free abelian group of finite rank has only finitely many subgroups of bounded index. Indeed every subgroup of index at most $M$ contains $M!$ times the group, and the corresponding quotient is finite. Choose one nonzero generator $b_j$ for each of these finitely many ideals. If $xk_0=b_jk_0$, then $x=b_ju$ for a unit $u$, since each generator divides the other. Consequently $y-\tau(u)=y-\tau(x)+\tau(b_j)$ is uniformly bounded.

Every point of $H$ is therefore within a fixed distance of the real span of $A$. A proper linear subspace of $H$ cannot have this property, since multiples of a nonzero perpendicular vector have unbounded distance from it. Hence $A$ spans $H$ and $m=r-1=s+t-1$. Finally choose lifts of a free basis of $A$. They generate a free abelian subgroup mapping isomorphically onto $A$, and every unit is uniquely a product of an element of this subgroup and an element of the finite cyclic kernel. Thus $k_0^*\cong\mu(k)\times\mathbf Z^{s+t-1}$, where $\mu(k)$ is the group of roots of unity in $k$.
