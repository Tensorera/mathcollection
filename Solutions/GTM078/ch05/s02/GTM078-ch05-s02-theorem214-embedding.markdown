# V§2 Theorem 2.14, verification that α is an embedding

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s02-reduced-products-and-ultraproducts.tex#L558-L604)

**Label:** V§2 Theorem 2.14, verification that α is an embedding

**Status:** Solved

For every finite nonempty set $E\subseteq A$, the cone of indices containing $E$ belongs to $U$. At every index in that cone the chosen representatives of elements of $E$ have their prescribed values. Hence if $a\ne b$, their representatives disagree on the cone for $\{a,b\}$, so $\alpha(a)\ne\alpha(b)$.

For $b=f^A(a_1,\ldots,a_n)$ take the cone containing all the inputs and $b$. On it the representatives satisfy $f(\lambda a_1,\ldots,\lambda a_n)=\lambda b$ because the finitely generated structures are substructures of $A$. Thus the equality holds modulo $U$, including the nullary case. For any fundamental relation and tuple, on the cone containing its entries the relation has exactly its truth value in $A$. The truth set belongs to $U$ precisely when the relation holds in $A$. This proves both preservation and reflection and completes the embedding proof.
