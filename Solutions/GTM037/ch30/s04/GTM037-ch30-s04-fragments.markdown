# Theory of Types — Identifying the lower-order fragments

**Label:** Theory of Types — first- and second-order formulas

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L58)

**Status:** Solved

Restrict quantified variables to individual variables of type $o$, allow individual constants, and permit relation and operation constants with all argument and result types $o$. The recursive term and satisfaction clauses then coincide with first-order semantics. Equality between relation constants can be replaced by universal pointwise equivalence. For the second-order fragment also permit relation variables of types $(o,\ldots,o)$ and operation variables with individual inputs and output. Their full ranges are precisely the ordinary relations and functions on the individual domain. Relation equality again has an extensional first-order expansion. Induction on formulas proves preservation of truth in both embeddings.

Every first- or second-order structure in these languages admits its full type hierarchy, and restriction recovers its original interpretation. Thus a finitely satisfiable but unsatisfiable second-order theory remains such in type theory. The categorical arithmetic and complete ordered-field examples still obstruct the upward and downward Löwenheim–Skolem theorems. An effective enumeration of full type validities would enumerate the second-order validities by restricting to their effective syntactic fragment.
