# V. Notes 4.

**Label:** V. Notes 4.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM075/chapters/ch05-s01-notes.tex#L22-L26)

Over an algebraically closed field every finite-dimensional simple representation of an abelian group is one-dimensional, since commuting operators have a common eigenvector. Linear reductivity therefore decomposes finite polynomial representations into characters. Applying this to finite translation spaces shows that characters span the coordinate algebra, since evaluating an eigenfunction after translation at the identity expresses it as a scalar times its character. Distinct characters are linearly independent. Indeed translating a shortest relation and subtracting a multiple of it eliminates one term while retaining another by choosing a group element distinguishing two characters. Thus the Hopf algebra is $F[X(G)]$. Finite algebra generators involve finitely many characters, which must generate the character group by independence. In positive characteristic $p$, $z^p=1$ implies $z=1$, excluding $p$-torsion.

Conversely decompose $A$ into a free part and finite cyclic factors. Each cyclic factor of order $m$ contributes $F[t]/(t^m-1)$, a product of copies of $F$ by coprimality to the characteristic and algebraic closure. Thus $F[A]$ is a finite product of Laurent polynomial rings, reduced and finitely generated. The Nullstellensatz realizes it faithfully as functions on its $F$-points, which form the abelian group $\operatorname{Hom}(A,F^*)$. Comparing coefficients in $\delta f=f\otimes f$ and $\varepsilon f=1$ shows the group-like elements are precisely the basis elements of $A$. For any comodule write $v\mapsto\sum_a v_a\otimes a$. Coassociativity gives $v_a\mapsto v_a\otimes a$ and the counit gives $v=\sum_a v_a$. The resulting direct weight decomposition admits complements weight by weight, proving linear reductivity. Pullback of characters and precomposition on point groups reverse arrows. The identifications by evaluation and by basis elements commute with these maps, giving the stated natural equivalence.
