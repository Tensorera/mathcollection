# Chapter 3, Section 6, 6.25 Lack of Completely Commutative Lattices.

**Label:** 6.25 Lack of Completely Commutative Lattices.

[Source, lines 217–225](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch03-s06-bialgebras.tex#L217)

**Status:** Solved

For a poset with binary infima and suprema, either bracketing of a threefold meet is the greatest lower bound of all three elements, giving associativity. Symmetry and repeated entries give commutativity and idempotence. The join laws follow dually, and the inequalities $x\le x\vee y$, $x\wedge y\le x$ give absorption.

Conversely put $x\le y$ iff $x\wedge y=x$. Idempotence, commutativity and associativity give respectively reflexivity, antisymmetry and transitivity. Absorption shows this is equivalent to $x\vee y=y$: if $x\wedge y=x$ then $y\vee x=y\vee(y\wedge x)=y$, and conversely $x\wedge y=x\wedge(x\vee y)=x$. The meet lies below both arguments, and if $z$ lies below both then $z\wedge(x\wedge y)=(z\wedge x)\wedge y=z$. The dual calculation proves the join property. These constructions are inverse, including on the empty set. In any nontrivial lattice a distinct comparable pair exists by taking a join with two distinct elements. On that two-element sublattice the matrix with rows $(0,1),(1,0)$ gives meet of row joins equal to one and join of column meets equal to zero. Thus the complete-commutativity conclusion of the text follows as well.
