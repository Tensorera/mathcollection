# Lemma 14.23. — Computing a spectrally represented function

**Label:** Lemma 14.23.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L571)

**Status:** Solved

Fix a representing sentence $\varphi$ and adjoin to its finite vocabulary the designated unary input and output predicates if necessary. For an input tuple $\bar x$, enumerate domain sizes $N=1,2,\ldots$. On $\{0,\ldots,N-1\}$ enumerate all interpretations of the finitely many relation symbols in this vocabulary, using the finite bit tables of their Cartesian powers. Symbols outside the vocabulary can be interpreted as empty.

For each table, count the input predicate sizes and discard it unless they equal $\bar x$. Evaluate $\varphi$ by its syntax tree, trying all domain elements at quantifiers. On finding a satisfying table return the size of the output predicate. All operations at a fixed stage are finite and effective. Condition 14.22(i) guarantees termination because a finite witness can be relabeled onto one of these domains. Condition (ii) guarantees that every successful table yields $f(\bar x)$. Thus the procedure computes $f$ recursively.
