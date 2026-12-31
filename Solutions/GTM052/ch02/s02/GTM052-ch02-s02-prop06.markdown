# Proposition 2.6.

**Label:** Proposition 2.6.

[Source and embedded affine checks](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch02-s02-schemes.tex#L247-L269) · [Related exercise](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch02-s02-ex01-exercises.tex#L129)

**Status:** Solved

For $V$ affine with $A=A(V)$, the point map $\beta(P)=\mathfrak m_P$ is bijective onto the maximal ideals by the Nullstellensatz. For an ideal $J\subseteq A$, the inverse image of $V_{\operatorname{Spec}A}(J)$ is precisely the common zero set of $J$ on $V$. Every closed subset of $V$ arises this way. This proves the claimed homeomorphism onto the closed points.

On a basic open $D(f)$ the section ring is $A_f$. Its trace on the variety is the affine principal open with coordinate ring $A_f$, by adjoining an inverse to $f$. Evaluation of $a/f^m$ at a closed point is exactly the image in the residue field $A_{\mathfrak m_P}/\mathfrak m_PA_{\mathfrak m_P}=k$, correcting the malformed quotient in line 257. The resulting regular function is $a(P)/f(P)^m$. Thus the comparison map $\mathcal O_{\operatorname{Spec}A}\to\beta_*\mathcal O_V$ is an isomorphism on a basis, compatibly with restrictions, and hence on every open by gluing. Prime ideals correspond to irreducible closed subsets of $V$ with the same inclusion relations and closed conditions, identifying the underlying space with $t(V)$.

For general $V$ the image in $t(V)$ of an affine open $U$ is the open of irreducible closed subsets meeting $U$, identified with $t(U)$ by intersection and inverse closure. The affine argument thus covers $t(V)$ by affine schemes. The structural map to $\operatorname{Spec}k$ is given by constant functions. For a variety morphism, closure of the image on irreducible closed subsets is continuous because the inverse image of $t(Z)$ is $t(f^{-1}Z)$. Pullback of regular functions gives the sheaf map on corresponding opens. Locally on affine source and target this is the spectrum morphism induced by the coordinate-ring map, so it is local on stalks.

Conversely a $k$-scheme morphism carries a closed point to a closed point. Indeed on affine neighborhoods its residue field embeds over $k$ into $k$, hence is $k$, and a point in a finite-type affine $k$-scheme with residue field $k$ is maximal. Closedness can be tested on the affine cover. On corresponding affine opens the induced homomorphism of coordinate rings determines a variety morphism agreeing with the scheme map on these closed points. Such morphisms agree on overlaps because their point maps agree, so they glue. The scheme maps then agree on an affine cover since they have the same coordinate-ring homomorphisms. This proves full faithfulness. Restricting the affine comparison to the closed-point subspace recovers the original sheaf, since inverse image along an inclusion followed by direct image back to the subspace recovers the given sheaf on stalks.
