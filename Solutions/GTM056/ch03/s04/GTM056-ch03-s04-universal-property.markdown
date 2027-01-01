# Theorem 4.2, verification of the free-product universal property

**Label:** Theorem 4.2, verification of the free-product universal property

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch04-s04-free-products-of-groups.tex#L102)

**Status:** Solved

Given homomorphisms $\psi_i:G_i\to H$, define $f(1)=1$ and send a reduced word $g_1\cdots g_m$ with $g_j\in G_{i_j}$ to the ordered product $\psi_{i_1}(g_1)\cdots\psi_{i_m}(g_m)$. Uniqueness of reduced form makes this well defined.

The product of two reduced words is obtained by concatenating and repeatedly combining adjacent letters from one factor, deleting any identity produced. Replacing $a,b\in G_i$ by $ab$ preserves the image product because $\psi_i(a)\psi_i(b)=\psi_i(ab)$. Deleting an identity also preserves it. Each reduction shortens the word, so after finitely many steps the image is still the original product of the two image words. Thus $f$ is a homomorphism. Single-letter words show $f\varphi_i=\psi_i$. Every element is a product of such letters, so any other homomorphism satisfying these equations must coincide with $f$.
