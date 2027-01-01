# Definition.

**Label:** Definition.

[Source and reader modifications](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch02-s01-sheaves.tex#L8-L34)

**Status:** Solved

Let $\operatorname{Open}(X)$ be the category of opens with one arrow $V\to U$ when $V\subseteq U$. Assigning the restriction map $\rho_{UV}$ to this arrow gives a contravariant functor because the identity and composition axioms are exactly (1) and (2). Conversely the object and arrow assignments of such a functor give the original data. Under the book's convention one must also require (0), that the empty open have the zero group. A general contravariant functor need not satisfy this normalization.

For sets replace groups by sets and restrictions by functions. The empty open is assigned a singleton. For rings replace groups by rings and use ring homomorphisms for the restrictions, assigning the zero ring to the empty open with the convention that it is allowed. The separatedness axiom for sets says that two sections agreeing on all members of a cover are equal. For rings or abelian groups this is equivalent to applying the printed zero-section axiom to the difference. In every case compatible sections must admit a unique glued section. Restrictions preserving the operations imply that sums and products of glued sections are the gluings of the corresponding local sums and products.

For a general category $C$ the presheaf data are a functor $\operatorname{Open}(X)^{\mathrm{op}}\to C$, with terminal value at the empty open if that object exists and the book's normalization is imposed. If $C$ has the required products and equalizers, the sheaf condition is that $F(U)$ be the equalizer of the two restriction arrows from $\prod_i F(U_i)$ to $\prod_{i,j}F(U_i\cap U_j)$. This formulation expresses existence and uniqueness without using elements or subtraction. Without these limits one can instead require the corresponding diagram to have the stated universal property with vertex $F(U)$.
