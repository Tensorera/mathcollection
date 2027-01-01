# §2. Infinite Galois Theory and Ramification Theory

**Label:** Appendix §2, residue fields and inertia groups

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/back01-s02-infinite-galois-theory-and-ramification-theory.tex#L41) · [Closedness and exactness](../../../../ConvertedLatex%28EN%29/GTM083/chapters/back01-s02-infinite-galois-theory-and-ramification-theory.tex#L80) · [Restriction](../../../../ConvertedLatex%28EN%29/GTM083/chapters/back01-s02-infinite-galois-theory-and-ramification-theory.tex#L112) · [Infinite places](../../../../ConvertedLatex%28EN%29/GTM083/chapters/back01-s02-infinite-galois-theory-and-ramification-theory.tex#L135)

## Solution

**Residue fields.** For an algebraic number field $k$, possibly infinite, reduction modulo a prime $\mathfrak p$ above $p$ gives an integral domain algebraic over $\mathbb F_p$, since every algebraic integer satisfies a monic integral polynomial. A nonzero element belongs to a finite subfield and has an inverse there. Thus the residue domain is a field. Its Galois group over $\mathbb F_p$ is abelian because restriction identifies it with an inverse limit of cyclic finite-field Galois groups.

**Closedness and residue exactness.** Let $K/k$ be Galois, with a chosen prime $P$ above $\mathfrak p$. In the decomposition group $Z$, the condition $\sigma(\alpha)\equiv\alpha\pmod P$ is closed for each fixed integral $\alpha$: its conjugates are finite in number and each prescribed image defines a closed and open condition. Intersecting these sets gives a closed subgroup $T$, precisely the kernel of the residue action. The residue action is surjective by finite-level surjectivity and compactness. More explicitly, for each finite Galois intermediate extension impose the prescribed residue automorphism and stabilization of the restricted prime. There is a lift at that finite level, and an automorphism lifting it can be adjusted by a conjugacy automorphism over the finite field to stabilize $P$. The resulting closed requirements have the finite intersection property, by taking composita. Compactness supplies a simultaneous lift. This proves the asserted exact sequence.

**Restriction of inertia.** For a prime $\mathcal D$ of the algebraic closure over $P$, lift an inertia element of $K/k$ to a decomposition automorphism at $\mathcal D$, using conjugacy of primes over $P$. Its action on the full residue field fixes the residue field of $K$. By the residue surjectivity just proved for $\overline{\mathbb Q}/K$, choose an automorphism fixing $K$ and stabilizing $\mathcal D$ whose residue action is the inverse. Their product is an inertia lift. The kernel of restriction consists exactly of inertia automorphisms fixing $K$, namely $T(\mathcal D/P)$. Thus the quotient is $T(P/\mathfrak p)$.

**Archimedean places.** Represent $w$ by an embedding $\psi$ and its conjugate. If $\sigma$ stabilizes the place, then $\psi\sigma=\psi$ or $\psi\sigma=\overline\psi$. The first forces $\sigma=1$. The second can give a distinct automorphism only if $\psi$ is nonreal and its restriction to $k$ is real. In that situation normality makes conjugation preserve $\psi(K)$, so $\psi^{-1}\overline\psi$ is an automorphism of order two fixing $k$. This proves the stated characterization of archimedean inertia.
