# Chapter VII, §1, verification of the homomorphism onto P₁

**Label:** Chapter VII, §1, verification of the homomorphism onto P₁

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch01-product-groups-of-vector-spaces.tex#L95)

**Status:** Solved

Let $T(\sum_i x_i'\times y_i)=\sum_i x_i'\times_1 y_i$. To see independence of presentation, it suffices to show that a zero sum maps to zero. Expand $y_i=\sum_j a_{ij}f_j$ in a left basis. Balancing and additivity give $0=\sum_j(\sum_i x_i'a_{ij})\times f_j$. Directness implies $\sum_i x_i'a_{ij}=0$ for each $j$. The corresponding expansion using $\times_1$ therefore also vanishes.

For two elements, concatenating their lists of product terms gives a presentation of their sum. Applying $T$ to this concatenation gives the sum of their images, so $T$ is additive. Every element of $P_1$ is a finite sum $\sum_i x_i'\times_1 y_i$ by the product axiom. The sum with $\times$ in place of $\times_1$ is a preimage. Hence $T$ is a surjective group homomorphism.
