# Example 5.8

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch05-s07-generalized-adjunction-formula-and-conductors.tex#L90)

**Label:** Example 5.8

**Status:** Solved

Write $v=\nu$. The parametrization $x=w^n$, $y=w^v$ identifies the coordinate ring with $k[w^n,w^v]$. Indeed the defining binomial is the only relation, as reduction to powers of $X$ less than $v$ gives distinct exponents after substitution by coprimality. Bézout's identity for $n,v$ gives fraction field $k(w)$, and $w$ is integral over the subring. Since $k[w]$ is integrally closed, this is its normalization. The inverse image of the origin has the unique underlying point $w=0$.

When $v$ is nonzero in $k$, the coefficient in the displayed adjunction calculation is $vx^{v-1}/(dy/dw)=vw^{n(v-1)}/(vw^{v-1})=w^{(n-1)(v-1)}$. Thus $\sigma_p=(n-1)(v-1)$. If the characteristic divides $v$, the literal cancellation in the printed calculation is invalid. Coprimality then ensures $n\ne0$ in $k$, and using the other partial derivative gives, up to sign, $ny^{n-1}/(dx/dw)=w^{v(n-1)-(n-1)}$, with the same order. The result also agrees with the conductor exponent: in each residue class modulo $v$ the least element of the semigroup $\langle n,v\rangle$ is $jn$ for some $0\le j<v$. The largest missing integer is therefore $(v-1)n-v$, and the conductor is one more.
