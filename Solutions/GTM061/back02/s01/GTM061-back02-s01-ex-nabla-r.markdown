# Appendix B, §1, the formula for ∇ᵣ

**Label:** Appendix B, §1, the formula for ∇ᵣ

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/back02-s01-direct-sums-and-products.tex#L182)

**Status:** Solved

Let $i_k:G\to G^r$ insert its argument into the $k$th coordinate and put zero in the other coordinates. Every tuple has the decomposition
$$(x_1,\ldots,x_r)=\sum_{k=1}^r i_k(x_k).$$
Since $\nabla_r$ is a homomorphism and $\nabla_ri_k=1_G$, applying it to this equality gives
$$\nabla_r(x_1,\ldots,x_r)=\sum_{k=1}^r\nabla_ri_k(x_k)=x_1+\cdots+x_r.$$
Conversely, the sum of the coordinates is a homomorphism because $G$ is abelian, and its restriction to every coordinate summand is the identity. The direct-sum universal property therefore identifies it uniquely with $\nabla_r$.

In particular the binary map is the ordinary group operation. Composing the diagonal, the product of homomorphisms $f_1,\ldots,f_r$, and this map gives $x\mapsto\sum_k f_k(x)$ independently of the parenthesization.
