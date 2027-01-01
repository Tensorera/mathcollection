# §0.7 (10)

**Label:** §0.7 (10)

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch00-s07-character-theory.tex#L4-L6) · [Claim](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch00-s07-character-theory.tex#L56)

For compact abelian $G$, suppose $A$ is injective. Then $A$ is a homeomorphism onto the closed subgroup $A(G)$. For every character $\chi$ of $G$, the character $\chi\circ A^{-1}$ of $A(G)$ extends to $G$ by the character extension theorem for closed subgroups of locally compact abelian groups. Thus $\widehat A$ is onto. Conversely, if $\widehat A$ is onto, every character is trivial on $\ker A$. Separation of points makes the kernel trivial.

Surjectivity of $A$ implies injectivity of pullback. Conversely, if $A(G)$ is proper, the nontrivial compact quotient $G/A(G)$ has a nontrivial character. Its pullback belongs to $\ker\widehat A$. This proves the second equivalence and consequently the automorphism assertion in the compact setting.

**Source defect.** Line 6 allows general locally compact abelian groups. In that generality injectivity of $\widehat A$ only forces density of $A(G)$. For example take $G=\mathbb R\times\mathbb T$, with $\mathbb T=\mathbb R/\mathbb Z$, and $A(x,z)=(0,x\bmod1)$ would have closed image, so instead use $G=\mathbb R\times\mathbb T^{\mathbb N}$ and $A(x,(z_j))=(x,z_1,z_2,\ldots)$ with the following explicit modification. A simpler counterexample is the discrete group $G=\bigoplus_{n\ge1}\mathbb Z$ replaced by the locally compact group $G=\mathbb Z^{(\mathbb N)}\times\mathbb T^{\mathbb N}$. Define $A((n_1,n_2,\ldots),(z_1,z_2,\ldots))=((n_2,n_3,\ldots),(\alpha n_1\bmod1,z_1,z_2,\ldots))$ for irrational $\alpha$. This continuous injective map has dense proper image, so its dual is injective. Its dual is not onto either, since on the first integer coordinate every pulled-back character has frequency in $\alpha\mathbb Z\bmod1$. Both equivalences fail without an additional hypothesis. The unrestricted claims therefore cannot be proved.
