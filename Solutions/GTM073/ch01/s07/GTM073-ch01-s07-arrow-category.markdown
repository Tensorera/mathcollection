# The category of morphisms

**Label:** The category of morphisms

**Status:** Solved

[Source and diagram](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch01-s01-ss07-categories-products-coproducts-and-free-objects.tex#L41-L43)

For objects $f:A\to B$ and $g:C\to D$ of the new category, an arrow $(\alpha,\beta):f\to g$ satisfies $g\alpha=\beta f$. Such pairs form a subset of $\operatorname{Hom}(A,C)\times\operatorname{Hom}(B,D)$, with their endpoints recorded.

If $(\gamma,\delta):g\to h$ is another arrow, put $(\gamma,\delta)(\alpha,\beta)=(\gamma\alpha,\delta\beta)$. The required square commutes because $h\gamma\alpha=\delta g\alpha=\delta\beta f$. Composition is associative in each coordinate. The pair $(1_A,1_B)$ satisfies $f1_A=1_Bf$ and is the identity at $f$.

If the two components are equivalences, the equality $g\alpha=\beta f$ gives $f\alpha^{-1}=\beta^{-1}g$, so the componentwise inverse is an arrow in the opposite direction. Conversely, a two-sided inverse pair provides inverses for both components.
