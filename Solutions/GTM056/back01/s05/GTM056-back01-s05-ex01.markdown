# 5.1

**Label:** 5.1

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch09-s05-conditions-for-a-quotient-space-to-be-a-hausdorff-space.tex#L93)

**Status:** Solved

(a) For each $y\in Y$, the equation $f(g(y))=y$ supplies a preimage under $f$. If $g(y)=g(y')$, applying $f$ gives $y=y'$. Thus $f$ is onto and $g$ is injective.

(b) Continuity gives openness of $f^{-1}(U)$ whenever $U$ is open. Conversely, if $f^{-1}(U)$ is open in $X$, then $g^{-1}(f^{-1}(U))=(fg)^{-1}(U)=U$ is open in $Y$. This is the quotient criterion.

(c) The continuous map $g:Y\to g(Y)$ is bijective and its inverse is the continuous restriction $f|_{g(Y)}$. Thus $g$ is a homeomorphism onto this subspace.

(d) A subspace of a Hausdorff space is Hausdorff by intersecting separating open neighborhoods with the subspace. Apply this to $g(Y)$ and use (c).
