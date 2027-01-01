# Proposition 9.6.

**Label:** Proposition 9.6.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch05-s04-ss09-radical-extensions.tex#L117-L141)

Put $n=[E:K]$ and induct on $n$, the case $n=1$ requiring no adjunction. For $n>1$ the finite solvable group $G=\operatorname{Gal}(E/K)$ has a normal subgroup $H$ of prime index $p$. Since $p\mid n$, the characteristic is different from $p$. Adjoin a primitive $p$th root $\zeta$ and set $M=K(\zeta)$ and $N=EM$. The extension $M/K$ is radical since $\zeta^p=1$. The field $N$ is finite Galois over $M$, being the splitting field over $M$ of a separable splitting family for $E/K$.

Restriction gives an injection $\theta:\operatorname{Gal}(N/M)\to G$. Normality of $E/K$ ensures preservation of $E$, and any element in the kernel fixes both $E$ and $M$. Thus $[N:M]$ divides $n$ and the group is solvable. If the image is proper, the degree is smaller than $n$, so induction gives a radical extension of $M$ containing $N$. Concatenating with $M/K$ finishes this case.

Otherwise $J=\theta^{-1}(H)$ is normal of index $p$. Its fixed field $P$ is cyclic of degree $p$ over $M$. Since $M$ contains $\zeta$, Theorem 7.11 gives $P=M(u)$ with $u^p\in M$. Now $N/P$ is Galois with solvable group $J$ and degree $n/p$, still prime to the characteristic. Induction supplies a radical extension of $P$ containing $N$. Concatenating the towers over $P$, $M$ and $K$ yields a radical extension containing $E$. The source's line 141 uses $[F:K]$ where the induction parameter is $[E:K]$.
