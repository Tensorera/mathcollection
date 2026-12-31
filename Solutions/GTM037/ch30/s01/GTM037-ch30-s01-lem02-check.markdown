# Lemma 30.2. — Weak second-order witnesses

**Label:** Lemma 30.2.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s01-weak-second-order-logic.tex#L35)

**Status:** Solved

If $A\preccurlyeq B$, transfer either existential assertion to $A$, choose a witness there, then transfer the matrix with that witness back to $B$. This gives precisely the two clauses of (ii).

Conversely induct on formulas with individual parameters in $A$ and finite-set parameters contained in $A$. Terms agree because $A$ is a substructure. Relations, equality and membership in the same finite sets therefore agree. Boolean operations preserve agreement. An existential witness in $A$ is legal in $B$ and the matrix transfers by induction. For an existential assertion true in $B$, clause (ii) gives either an element of $A$ or a finite subset of $A$ satisfying the matrix in $B$. Induction transfers the matrix to $A$. Negation handles both universal quantifiers, proving (i).
