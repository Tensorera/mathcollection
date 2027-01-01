# Operator Groups

**Label:** Operator Groups — theorems about Ω-groups

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch01-s10-operator-groups.tex#L18-L32) · [Isomorphism theorems](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch01-s07-quotient-groups-and-the-noethertextsuperscriptdag-isomorphism-theorems.tex#L28-L48) · [Correspondence](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch01-s08-subgroups-of-the-image.tex#L4-L6)

Let $f:G\to H$ commute with all operators. Its image is stable because $f(x)^\omega=f(x^\omega)$, and its ordinary normal kernel is stable because $1^\omega=1$. Line 30 places the image in $G$ in error. It is a subgroup of the codomain $H$.

For a normal stable subgroup $N$, the rule $(Nx)^\omega=Nx^\omega$ is well-defined since $xy^{-1}\in N$ implies $x^\omega(y^\omega)^{-1}\in N$. It preserves products, and the natural projection is an operator epimorphism with kernel $N$. If $N\le\ker f$, the map $Nx\mapsto f(x)$ is well-defined, multiplicative and commutes with operators. It is unique with the required composite because projection is onto. Its image is $f(G)$ and kernel $(\ker f)/N$, giving the first isomorphism theorem at $N=\ker f$.

Restricting the projection to a stable subgroup $S$ gives kernel $S\cap N$ and image $NS/N$, proving $S/(S\cap N)\simeq^\Omega NS/N$. For normal stable $N\le M$, the operator epimorphism $Nx\mapsto Mx$ has kernel $M/N$, proving $(G/N)/(M/N)\simeq^\Omega G/M$.

Images and preimages of stable subgroups under $f$ are stable by its defining equation. For $S\ge\ker f$ we have $f^{-1}(f(S))=S\ker f=S$, and for $T\le f(G)$ we have $f(f^{-1}(T))=T$. These give inverse inclusion-preserving correspondences. Conjugation passes through $f$, so normal subgroups correspond relative to $G$ and $f(G)$.

The identity commutes with each operator, and so does any composite of maps commuting with it. If $f$ is bijective, substituting $x=f^{-1}(y)$ in $f(x^\omega)=f(x)^\omega$ shows that $f^{-1}$ also commutes with each operator. Thus the equivariant endomorphisms form a submonoid of $\operatorname{End}G$ and the equivariant automorphisms form a subgroup of $\operatorname{Aut}G$.
