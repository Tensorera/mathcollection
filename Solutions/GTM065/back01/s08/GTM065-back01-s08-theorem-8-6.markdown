# Appendix, Theorem 8.6 — reconstruction of a neutral Tannakian category

**Label:** Appendix, Theorem 8.6 — reconstruction of a neutral Tannakian category

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/back01-s08-higgs-bundles-and-representations-of-kahler-groups.tex#L37)

For a neutral Tannakian category with fibre functor $F$, form the coefficient coalgebra $A=\int^{V}F(V)^*\otimes F(V)$. Concretely this is the direct sum of coefficient spaces on a small skeleton modulo $[\ell\circ F(u),v]_V=[\ell,F(u)v]_W$ for $u:V\to W$. Matrix coalgebra comultiplication and evaluation descend to this quotient. Tensor product gives multiplication by $[\ell,v]_V[m,w]_W=[\ell\otimes m,v\otimes w]_{V\otimes W}$. Symmetry makes the multiplication commutative, the unit gives its identity, and duals give the antipode. Thus $A$ is a commutative Hopf algebra. By the coefficient relations its algebra maps to any complex algebra $R$ are exactly natural tensor automorphisms of $R\otimes F$. Hence $\operatorname{Spec}A=\operatorname{Aut}^{\otimes}(F)$.

Apply the standard abelian coend reconstruction theorem for an exact faithful functor to finite-dimensional vector spaces. It identifies the category with the finite-dimensional $A$-comodules by the universal coaction on each $F(V)$. Exactness, faithfulness and finite dimensionality are exactly its hypotheses here. The multiplication and antipode just constructed make this equivalence tensor compatible and dual compatible. Forgetting the universal coaction gives $F$, establishing the asserted equivalence of categories with fibre functors.
