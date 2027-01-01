# 17.2.5. Theorem. (ii) Reduction to unipotent matrices.

**Label:** 17.2.5. Theorem. (ii) Reduction to unipotent matrices.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss02-finitely-generated-nilpotent-groups.tex#L82)

**Status:** Solved

An $n$ by $n$ matrix has all characteristic roots equal to one precisely when its characteristic polynomial is $(z-1)^n$. Cayley–Hamilton then gives $(a-I)^n=0$. Conversely the latter identity forces every eigenvalue to satisfy $(\lambda-1)^n=0$, hence to equal one.

Suppose $\psi:G\to\mathrm{GL}_n(\mathbf Z)$ is faithful, polynomial in the Mal'cev coordinates, has a linear inverse on its image, and consists of unipotent matrices. If $P\in\mathrm{GL}_n(\mathbf Q)$ satisfies $P^{-1}\psi(G)P\le\mathrm{UT}_n(\mathbf Z)$, define $\phi(g)=P^{-1}\psi(g)P$. Conjugation and inverse conjugation are rational linear maps on the matrix entries. Thus $\phi$ remains faithful and polynomial, and its inverse is the composite of inverse conjugation with $\psi^{-1}$, hence linear. This proves the reduction used by the source.
