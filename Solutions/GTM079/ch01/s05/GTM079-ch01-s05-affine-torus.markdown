# §1.5 (5) — torus case of Theorem 1.11

**Label:** §1.5 (5) — torus case of Theorem 1.11

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s05-ergodicity.tex#L174-L182) · [Torus specialization](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s05-ergodicity.tex#L208-L214) · [Dual matrix](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch00-s08-endomorphisms-of-tori.tex#L88-L100)

Put $M=[A]^{\mathsf T}$. Theorem 1.11(ii)(a) says that every integer vector fixed by $M^k$ for some $k>0$ is fixed by $M$. Suppose $M$ has no root of unity other than possibly $1$ as an eigenvalue. Then $Q_k(M)=I+M+\cdots+M^{k-1}$ is invertible over $\mathbb C$, since the roots of $Q_k$ are precisely the nonidentity $k$th roots of unity. Factoring $M^k-I=Q_k(M)(M-I)$ gives the required implication, even when $M$ is not diagonalizable.

Conversely, a nonidentity eigenvalue $\lambda$ with $\lambda^k=1$ gives a complex vector in $\ker(M^k-I)$ outside $\ker(M-I)$. Both kernels are solution spaces of rational linear systems. Gaussian elimination gives rational bases spanning their complexifications, so some rational vector in the larger kernel lies outside the smaller one. Clearing denominators produces an integer counterexample. Transposition preserves the spectrum.

Part (ii)(b) is unchanged, with $B(x)=x^{-1}A(x)$ and the bracket denoting closed subgroup generation. Equivalently, the only integer vector $v$ with $Mv=v$ and $\gamma_v(a)=1$ is zero, since these are precisely the characters annihilating both generators. Theorem 1.11 now yields both directions of the claimed ergodicity criterion.
