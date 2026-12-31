# Chapter 1, Section 5, 5.15 Example. (semilattice correspondence)

**Label:** 5.15 Example. (semilattice correspondence)

[Source, lines 165–167](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s05-infinitary-theories.tex#L165)

**Status:** Solved

For an idempotent commutative monoid define $x\le y$ by $x+y=y$. Reflexivity follows from idempotence and antisymmetry from commutativity. If $x+y=y$ and $y+z=z$, then $x+z=x+(y+z)=(x+y)+z=z$. Thus this is a partial order. The identity $0+y=y$ makes $0$ least. Both inputs lie below $x+y$ by associativity and idempotence, and if $x,y\le z$ then $(x+y)+z=x+(y+z)=z$. Hence $x+y$ is their supremum.

Conversely binary supremum and the empty supremum in a finitely complete semilattice obey the monoid equations by uniqueness of least upper bounds. The recovered order is the original one since $x\vee y=y$ precisely when $x\le y$, and the recovered operations are the original ones by the first paragraph. Preserving $+$ and $0$ is equivalent by induction to preserving all finite suprema. It is stronger than monotonicity, for instance a constant map to the greatest element of a nontrivial two-element chain is monotone but fails to preserve $0$.
