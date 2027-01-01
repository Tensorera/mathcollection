# Proposition 19.16. — The existential witness criterion

**Label:** Proposition 19.16.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch19-elementary-equivalence.tex#L219)

**Status:** Solved

Assume elementarity. An existential sentence with parameters from $A$ true in $\mathfrak B$ is true in $\mathfrak A$. Choose a witness in $A$ and apply elementarity again to the matrix to obtain (ii).

Conversely assume (ii). Induct on formulas to prove agreement for assignments in $A$. Terms have identical values by 19.5. Equality and relations therefore agree by the substructure hypothesis. Negation, conjunction and disjunction preserve agreement by their truth tables.

If an existential formula holds in $\mathfrak A$, choose its witness there and use the induction hypothesis to obtain truth of the matrix in $\mathfrak B$. If it holds in $\mathfrak B$, condition (ii) supplies a witness from $A$, and the induction hypothesis transfers the matrix to $\mathfrak A$. Universal quantification follows from the equivalence with a negated existential negation. This proves full elementarity.
