# Proposition 21.22. — Existential normal form

**Label:** Proposition 21.22.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L230)

**Status:** Solved

Atomic formulas and their negations admit an empty existential prefix. Adding an existential quantifier to a formula already in existential form simply extends its prefix after avoiding bound-variable collisions.

For either Boolean connective, take equivalent forms $\exists\vec u\,P$ and $\exists\vec v\,Q$ with disjoint bound-variable lists, each absent from the other operand's free variables. The conjunction is equivalent to $\exists\vec u\exists\vec v(P\land Q)$ by combining the two witness tuples. The disjunction is equivalent to $\exists\vec u\exists\vec v(P\lor Q)$ because a witness for either disjunct can be supplemented by arbitrary values for the unused variables in the nonempty domain. Conversely a witness for the combined formula gives a true disjunct. These transformations retain all and only the original free variables. Structural induction proves the result.
