# Theorem 2.1.

**Label:** Theorem 2.1.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s02-the-product-of-cw-complexes-and-the-tensor-product-of-chain-complexes.tex#L34-L46) · [Theorem IV.7.2](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch04-s07-determination-of-incidence-numbers-for-a-regular-cell-complex.tex#L55-L85)

Let $E=e^m\times\sigma^n$. The closure of each product cell is the product of the two closed cells, with boundary $(\partial\overline e\times\overline\sigma)\cup(\overline e\times\partial\overline\sigma)$. Hence its faces are products of faces, and a codimension-one face lowers exactly one factor dimension by one.

(1) and (2). For a nonface the stated rules give zero, since either both factors change or the corresponding incidence in the changed factor is zero. For a facet the appropriate factor incidence is $\pm1$, with the additional factor $(-1)^m$ when the second coordinate changes. Thus every facet has incidence $\pm1$.

(3). A product 1-cell is an edge times a vertex or a vertex times an edge. Its endpoint coefficients are precisely the two endpoint coefficients of that edge, so they sum to zero.

(4). For a codimension-two face lowering only the first dimension, the two intermediate faces and their coefficient products are inherited from the first factor, giving sum zero. If only the second dimension is lowered, both products acquire $(-1)^{2m}=1$ and again cancel. In the remaining case the lower face is $e'\times\sigma'$ with both dimensions lowered by one. Write $a=[e:e']$ and $b=[\sigma:\sigma']$. Via $e'\times\sigma$ the product is $a(-1)^{m-1}b$. Via $e\times\sigma'$ it is $(-1)^mba$. These are opposite. The two paths exhaust the intermediate facets by the product face description.

All four conditions are verified. Theorem IV.7.2 therefore provides the compatible product-cell orientations realizing the proposed incidence numbers.
