# Appendix B, §2, correspondence with isomorphisms of subquotients

**Label:** Appendix B, §2, correspondence with isomorphisms of subquotients

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/back02-s02-additive-relations.tex#L53)

**Status:** Solved

Write $D=\operatorname{Dom}F$, $K=\ker F$, $R=\operatorname{Im}F$ and $J=\operatorname{Ind}F$. The map
$$\phi:D/K\longrightarrow R/J,\qquad x+K\longmapsto y+J\quad((x,y)\in F)$$
is well defined. Changing $y$ changes it by an element of $J$, and changing $x$ by $k\in K$ permits the same output because $(k,0)\in F$. Addition of pairs proves the homomorphism law.

It is onto by definition of $R$. If $y\in J$, subtraction of $(0,y)$ from $(x,y)$ gives $(x,0)\in F$, so it is injective. Its inverse is the corresponding map for the inverse relation.

Conversely let $K\le D\le A$, $J\le R\le B$ and let $\phi:D/K\to R/J$ be an isomorphism. Define $F=\{(x,y)\in D\times R:\phi(x+K)=y+J\}$. It is a subgroup. Surjectivity and existence of coset representatives give domain $D$ and image $R$. Injectivity and the zero-coset condition give kernel $K$ and indeterminacy $J$. The resulting isomorphism is precisely $\phi$. Conversely this formula recovers all pairs of the original relation, proving the correspondence for the specified subquotients.
