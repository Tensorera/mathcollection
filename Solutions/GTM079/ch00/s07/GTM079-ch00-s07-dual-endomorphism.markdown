# §0.7 (10)

**Label:** §0.7 (10)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch00-s07-character-theory.tex#L4-L6) · [Claim](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch00-s07-character-theory.tex#L56)

For compact abelian $G$, suppose $A$ is injective. Then $A$ is a homeomorphism onto the closed subgroup $A(G)$. For every character $\chi$ of $G$, the character $\chi\circ A^{-1}$ of $A(G)$ extends to $G$ by the character extension theorem for closed subgroups of locally compact abelian groups. Thus $\widehat A$ is onto. Conversely, if $\widehat A$ is onto, every character is trivial on $\ker A$. Separation of points makes the kernel trivial.

Surjectivity of $A$ implies injectivity of pullback. Conversely, if $A(G)$ is proper, the nontrivial compact quotient $G/A(G)$ has a nontrivial character. Its pullback belongs to $\ker\widehat A$. This proves the second equivalence and consequently the automorphism assertion in the compact setting.

**General locally compact abelian groups.** Pullback is a homomorphism continuous for the compact-open topology, since the condition $\widehat A\gamma(C)\subset U$ for compact $C$ and open $U$ amounts to $\gamma(A(C))\subset U$. The kernel argument above still gives injectivity of $A$ when $\widehat A$ is onto. Also $\widehat A$ is injective exactly when $A(G)$ is dense, by continuity of characters and the same quotient argument with $\overline{A(G)}$.

Let $G=\mathbb Z^{(\mathbb N)}\times\mathbb T^{\mathbb N}$ with discrete direct sum and compact product, where $\mathbb T=\mathbb R/\mathbb Z$. Define $A((n_1,n_2,\ldots),(z_1,z_2,\ldots))=((n_2,n_3,\ldots),(\alpha n_1\bmod1,z_1,z_2,\ldots))$ for irrational $\alpha$. Each coordinate is continuous, including the discrete tail map. Irrationality makes $n_1$ recoverable from $\alpha n_1\bmod1$, and the other inputs are copied. The first circle output ranges over a countable dense subgroup (an infinite subgroup of the circle has arbitrarily small positive representatives), independently of all other outputs. Thus $A$ is injective with dense proper image. Its dual is injective but misses the character $(-1)^{n_1}$, since restricting any pullback to the first integer summand gives $e^{2\pi i k\alpha n_1}$ for some integer $k$ by the circle character formula. This disproves both equivalences as stated.

**Automorphisms.** The final equivalence holds in full for topological automorphisms. If $A$ is one, pullback by $A^{-1}$ continuously inverts $\widehat A$. Conversely if $\widehat A$ is one, so is its dual by the same argument. Under the evaluation isomorphism $J$ of §0.7 (3),
$\widehat{\widehat A}(Jx)(\gamma)=Jx(\gamma\circ A)=J(Ax)(\gamma)$,
so $A$ is a topological automorphism.
