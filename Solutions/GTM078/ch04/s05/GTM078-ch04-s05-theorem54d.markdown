# IV§5 Theorem 5.4(d), restriction bijection verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch04-s05-boolean-powers.tex#L43-L55)

**Label:** IV§5 Theorem 5.4(d), restriction bijection verification

**Status:** Solved

For the disjoint union $X=X_1\sqcup X_2$, restrictions of a continuous $c:X\to A$ to the two components are continuous. They determine $c$ because the components cover $X$, so $\alpha(c)=(c|_{X_1},c|_{X_2})$ is injective.

Given continuous $c_i:X_i\to A$, define $c(x)=c_i(x)$ for $x\in X_i$. Disjointness gives a unique function. The preimage of any open subset of $A$ is the union of its relatively open preimages in the two open components, hence is open in $X$. Thus $c$ is continuous and $\alpha$ is onto. Pointwise operations commute with restriction, including constant functions, so the bijection is an isomorphism. Using $(B_1\times B_2)^*\cong B_1^*\sqcup B_2^*$ gives the asserted Boolean-power decomposition.
