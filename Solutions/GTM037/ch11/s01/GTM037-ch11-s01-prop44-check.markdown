# Proposition 11.44. — Effective syntactical interpretations

**Label:** Proposition 11.44.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L926)

**Status:** Solved

For a term code first test membership in the old term-code set. On that domain parse the finite tree. A variable is translated by decoding its index and encoding the corresponding target variable. An operation symbol is translated by the given partial recursive symbol map, which is defined on all valid operation codes. Recursively translate its arguments and concatenate. This terminates by structural descent.

For a formula code use the analogous domain test. Translate equality using the two translated terms. For a relation atom obtain the target defining formula from the effective relation map and substitute the translated argument terms simultaneously by 10.75, with the appropriate arity read from the input. A uniform algorithm implements the same finite-list substitution for arbitrary finite arity by scanning the argument list and freshening conflicting binders. Boolean constructors are copied with translated children. A universal quantifier becomes the universal quantifier on the corresponding target variable with antecedent the fixed domain formula $\chi$ instantiated at that variable. All code assembly is effective.

For inputs outside the stipulated domains let the respective algorithms diverge. These are the required partial recursive functions. In Definition 11.43 the relation-defining formulas must belong to the target language $\mathcal L'$, as the effectiveness condition and translation clauses require.
