# I§4 Theorem 4.7, arbitrary joins in Eq(A)

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch01-s04-complete-lattices-equivalence-relations-and-algebraic-lattices.tex#L78-L86)

**Label:** I§4 Theorem 4.7, arbitrary joins in Eq(A)

**Status:** Solved

**Source correction.** Line 85 indexes products beginning with $\theta_{i_0}$, so there are no products when $I=\varnothing$. For nonempty $A$ their union would be empty, whereas the empty join in $\operatorname{Eq}(A)$ is $\Delta_A$. Include the empty product $\Delta_A$, or assume $I\ne\varnothing$.

With the empty product included, membership in the union means that the two endpoints are connected by a finite path, possibly stationary, with each edge belonging to some $\theta_i$. The length-zero paths give reflexivity. Reversing edges and their order gives symmetry, and concatenating paths gives transitivity. Every $\theta_i$ occurs as a one-factor product. Any equivalence relation containing all $\theta_i$ contains the diagonal and the endpoints of every such path by induction on its length. Hence the union is the least equivalence relation containing all the $\theta_i$. For nonempty $I$ every factor already contains the diagonal, so the printed formula then agrees with this one.
