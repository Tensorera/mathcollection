# Proposition 21.21. — Universal normal form

**Label:** Proposition 21.21.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L222)

**Status:** Solved

Proceed by induction on the construction of $\varphi$. Atomic formulas and their negations are quantifier-free, so an empty universal prefix suffices. If a universal quantifier is added, first rename bound variables of the previously obtained prefix to avoid collisions, then prepend the new quantifier.

For a conjunction or disjunction, write the inductively obtained formulas as $\forall\vec u\,P$ and $\forall\vec v\,Q$, where the matrices are quantifier-free. Rename bound variables so the lists are disjoint and neither occurs free in the other operand. For either connective $\circ\in\{\land,\lor\}$ the result is equivalent to $\forall\vec u\forall\vec v(P\circ Q)$. This follows by repeatedly moving a universal quantifier across an operand in which its variable is absent. For disjunction, if neither universally quantified operand holds, two counterexample tuples refute the combined universal statement. The other direction is immediate. The transformations preserve exactly the free variables.
