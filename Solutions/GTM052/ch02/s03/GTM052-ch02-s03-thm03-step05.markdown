# Theorem 3.3. — Step 5.

**Label:** Theorem 3.3. — Step 5.

[Source and product compatibility verification](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch02-s03-first-properties-of-schemes.tex#L164-L166)

**Status:** Solved

Put $P_i=X_i\times_S Y$ and $P_{ij}=p_{1,i}^{-1}(X_i\cap X_j)$. By Step 4, both $P_{ij}$ and $P_{ji}$ represent pairs of compatible maps into $X_i\cap X_j$ and $Y$. The unique comparison maps preserving both projections are inverse. On a triple intersection the comparison maps preserve the condition that the first projection lie in the third open. Both composites and the direct comparison are morphisms of products preserving the two projections, so are equal by uniqueness. This supplies precisely the cocycle for gluing.

Let $P$ be the glued scheme. Its projections glue since the comparison maps preserve them. Moreover $p_1^{-1}(X_i)$ equals the image of $P_i$ in $P$: a point in another piece projecting into $X_i$ is in its identified overlap with $P_i$.

Given $S$-compatible maps $f:Z\to X$ and $g:Z\to Y$, put $Z_i=f^{-1}X_i$. On $Z_i\cap Z_j$ the two maps to the respective products land in $P_{ij}$ and $P_{ji}$. After the comparison isomorphism they have the same two projections, so agree by the universal property on the overlap. They therefore glue by Step 3 to a morphism $Z\to P$. Any other lift restricts over $Z_i$ to a map into $P_i$ with the prescribed projections and must equal the unique local lift there. Since the $Z_i$ cover, this proves global uniqueness and the product property.
