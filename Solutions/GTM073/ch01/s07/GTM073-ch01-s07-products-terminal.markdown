# Products as couniversal objects

**Label:** Products as couniversal objects

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch01-s01-ss07-categories-products-coproducts-and-free-objects.tex#L159-L161)

For objects $(B,(f_i))$ and $(D,(g_i))$ in the indicated category, a morphism $h:B\to D$ obeys $g_ih=f_i$ for every $i$. If $k:D\to E$ obeys $u_ik=g_i$, then $u_i(kh)=g_ih=f_i$, giving closure. Associativity is inherited, and $f_i1_B=f_i$ makes $1_B$ the identity at the first object.

An inverse in this category is necessarily an inverse in the original category. Conversely, an inverse of $h$ in the original category satisfies $f_ih^{-1}=g_i$ because $g_ih=f_i$. Hence it is a morphism of the required type and is an inverse in the new category.

The product property gives a unique arrow from every $(B,(f_i))$ to $(P,(\pi_i))$, precisely terminality. Dually, use objects $(B,(u_i:A_i\to B))$ with morphisms $h$ satisfying $hu_i=v_i$. Componentwise composition and identity laws hold as before. The coproduct property says there is a unique arrow from $(S,(\iota_i))$ to every such object, so the coproduct is initial. Theorem 7.10 gives uniqueness up to equivalence in both cases.
