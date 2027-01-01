# 10.1.1. Example. The torsion subgroup of the Cartesian product

**Label:** 10.1.1. Example. The torsion subgroup of the Cartesian product

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch03-s10-periodic-abelian-groups.tex#L14)

**Status:** Solved

Write $\widehat G=\prod_p\mathbf Z_p$ and $G=\bigoplus_p\mathbf Z_p$ over all primes. Every finite-support tuple is killed by the product of the primes in its support. Conversely, if $nf=0$ for $n>0$, then $f(p)=0$ at every prime not dividing $n$, since multiplication by $n$ is invertible modulo that prime. Thus the torsion subgroup is exactly $G$.

For any $f\in\widehat G$ and $n>0$, choose $g(p)=n^{-1}f(p)$ modulo $p$ for $p\nmid n$ and zero at the other primes. Then $ng-f$ has finite support. This proves divisibility of $\widehat G/G$. The quotient is nonzero, since the tuple with value one at every prime is not finitely supported.

If $G$ were a direct summand, a nonzero complement would be divisible by its isomorphism with that quotient. But any nonzero tuple $h$ is nonzero at some coordinate $p$, where $px=h$ is impossible. Hence no nonzero divisible subgroup exists in $\widehat G$, excluding such a complement.
