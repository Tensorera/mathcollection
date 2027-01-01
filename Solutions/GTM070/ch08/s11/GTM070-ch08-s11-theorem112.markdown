# Theorem 11.2.

**Label:** Theorem 11.2.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch08-s11-the-cohomology-of-product-spaces-the-kunneth-theorem-for-cohomology.tex#L109-L128)

Put $C=C(X,A)$, $D=C(Y,B)$ and choose the finite-free model $f:K\to C$ from Lemma 11.1. Write $K^\vee=\operatorname{Hom}(K,\mathbb Z)$ and $D^G=\operatorname{Hom}(D,G)$. Evaluation gives an isomorphism $K^\vee\otimes D^G\to\operatorname{Hom}(K\otimes D,G)$ since every $K_p$ is finite free and only finitely many bidegrees occur in each total degree.

Precomposition by $f$ and $f\otimes1$ gives the two horizontal maps of the source diagram. A homotopy inverse of $f$ induces homotopy inverses of both maps, using tensoring with the identity and precomposition of the homotopies. Commutativity follows by evaluating an elementary tensor at $a\otimes b$, obtaining $u(fa)v(b)$ on both paths. Thus the evaluation map for $C,D$ induces an isomorphism in cohomology. The relative Eilenberg–Zilber equivalence and the excision comparison identify its target cohomology with that of the product pair.

Apply algebraic Künneth to $K^\vee\otimes D^G$, whose first factor is a complex of free abelian groups. Reversing chain indices gives the split exact sequence with left term $\bigoplus_{p+q=n}H^p(K^\vee)\otimes H^q(D^G)$ and right term $\bigoplus_{p+q=n+1}\operatorname{Tor}(H^p(K^\vee),H^q(D^G))$. The left map sends tensor classes to their cocycle tensor. After the preceding identifications it is precisely the cross product. Therefore it is injective with direct-summand image, and the stated Tor group is its cokernel.

For naturality, a map of first-factor chain complexes lifts between chosen models by composing with the chosen equivalences and a homotopy inverse on the target model. Different such choices are homotopic. Naturality of the algebraic Künneth maps and evaluation therefore gives the canonical cokernel identification independently of models. The splitting itself is not asserted to be natural.
