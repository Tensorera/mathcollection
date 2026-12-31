# Chapter VI, §4, verification of the image of p*

**Label:** Chapter VI, §4, verification of the image of p*

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch06-s04-local-coefficients-in-cw-complexes.tex#L341)

**Status:** Solved

Choose an oriented lift $\tilde e$ of each oriented relative $n$-cell $e$, with orientation pulled back from the characteristic disk. The translates $h\tilde e$ form a basis of the relative cellular chain group upstairs. Thus this group is a free $\mathbb Z\Pi$-module on the chosen lifts. The local cellular cochain group downstairs is the product, over $e$, of the coefficient fibres at the chosen points $z_e$.

Trivialize the pulled-back system by transport from the chosen base lift and let $T_y:G_0\to G(p(y))$ be its identifications. Pullback of a cellular cochain $c$ has value $T_{\tilde z_e}^{-1}c(e)$ on $\tilde e$. Its value on $h\tilde e$ is the corresponding translate in $G_0$ because the two identifications differ by the deck action. Hence it defines an equivariant homomorphism. Each $T_{\tilde z_e}$ is invertible, so pullback is injective.

Conversely an equivariant homomorphism $a$ determines $c(e)=T_{\tilde z_e}a(\tilde e)$, independently of the chosen lift by equivariance. Cellular cochains permit arbitrary families of values, so this gives a cochain whose pullback is $a$. Finally the cellular coboundary is built from the natural connecting and restriction maps of successive skeleta. Pullback commutes with both and the trivialization is a morphism of local systems. Thus this degreewise identification is a cochain map with image exactly the asserted equivariant subgroup.
