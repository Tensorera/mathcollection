# V§2 Theorem 2.25, reduction to single universal Horn clauses

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s02-reduced-products-and-ultraproducts.tex#L1085-L1089)

**Label:** V§2 Theorem 2.25, reduction to single universal Horn clauses

**Status:** Solved

Every universal Horn axiom has the form $\forall\bar x\bigwedge_{j=1}^m C_j$, with each $C_j$ a Horn clause. Universal quantification distributes over finite conjunctions, so replacing this axiom by the separate sentences $\forall\bar x C_j$ preserves its models. Doing so for every axiom gives the asserted single-clause axiomatization.

In the algebraic language each atom is an equation. A one-element algebra makes all equations true and every negated equation false. Since such an algebra belongs to the class, no clause can consist entirely of negative literals. The Horn restriction permits at most one positive atom, so there is exactly one. The clause $\neg E_1\vee\cdots\vee\neg E_k\vee E$ is equivalent to $(E_1\wedge\cdots\wedge E_k)\to E$, or simply $E$ when $k=0$. Its universal closure is a quasi-identity.
