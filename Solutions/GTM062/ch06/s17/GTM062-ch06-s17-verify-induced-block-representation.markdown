# Faithfulness of the induced block representation.

**Label:** Faithfulness of the induced block representation.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss02-finitely-generated-nilpotent-groups.tex#L209)

**Status:** Solved

Let $Ha_1,\ldots,Ha_m$ be the right cosets. For each $g$ define the permutation $\pi_g$ by $Ha_i g=Ha_{i\pi_g}$ and put $h_i(g)=a_i g a_{i\pi_g}^{-1}\in H$. Then $\pi_{gg'}=\pi_g\pi_{g'}$ and

$$h_i(gg')=h_i(g)h_{i\pi_g}(g').$$

Define $M(g)$ by putting $\sigma(h_i(g))$ in block position $(i,i\pi_g)$ and zero in all remaining positions. This is exactly the formula in the source with its convention for arguments outside $H$. In every block row of $M(g)M(g')$ the only possible contribution is the product of the two indicated nonzero blocks. The displayed identity gives $M(gg')=M(g)M(g')$. Also $M(1)=I$, so $M(g^{-1})$ is the inverse.

If $M(g)=I$, the block permutation is the identity and every $\sigma(a_i g a_i^{-1})=I$. Faithfulness of $\sigma$ gives $a_i g a_i^{-1}=1$, hence $g=1$. The action permutes the coset-indexed copies of the representation space and applies $\sigma$ to the associated elements $h_i(g)$, which is the induced representation construction.
