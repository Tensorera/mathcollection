# Proposition 3.7, Segre product chart verification

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch03-s05-some-properties-of-projective-schemes.tex#L62)

**Label:** Proposition 3.7, Segre product chart verification

**Status:** Solved

Write $C=\bigoplus_{d\ge0}A_d\otimes_R B_d$ and take degree-one generators $\alpha_i$ of $A_1$ and $\beta_j$ of $B_1$. The source's reference to generators of the modules $A,B$ here is understood as generators of their degree-one pieces. Products of degree-one generators span each homogeneous piece of $A$ and $B$. Pair the factors of any two monomials of the same degree to see that the $\alpha_i\otimes\beta_j$ generate $C$ as an algebra.

Fix $a=\alpha_i$, $b=\beta_j$. Send $(u\otimes v)/(a\otimes b)^d$ to $(u/a^d)\otimes(v/b^d)$ for $u\in A_d$, $v\in B_d$. To prove this canonical map is an isomorphism, identify $A_{[a]}$ with the direct limit of $A_d$ under multiplication by $a$, and similarly $B_{[b]}$ with the limit under multiplication by $b$. Tensor products commute with direct limits in either variable. The diagonal indices $(d,d)$ are cofinal in the pairs of nonnegative integers, so the tensor is the limit of $A_d\otimes_R B_d$ under multiplication by $a\otimes b$. This is $C_{[a\otimes b]}$. The formula respects multiplication and is compatible with further localization. Thus the chart isomorphisms glue to $\operatorname{Proj}C\cong X\times_Y X'$ over the chosen affine target, proving local projectivity.
