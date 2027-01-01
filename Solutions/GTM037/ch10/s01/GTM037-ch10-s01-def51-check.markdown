# Definition 10.51. — Well-formedness of free substitution

**Label:** Definition 10.51.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L848)

**Status:** Solved

Replacing occurrences of a variable by a term in any term produces a term. Induct on term formation, treating a variable as a leaf and retaining each operation with the same number of transformed arguments. Hence free substitution in an atomic formula preserves its formation rule.

Proceed by induction on formulas. For negation and both binary connectives substitute in each child and reapply the original connective. In $\forall\beta\psi$, if $\beta=\alpha$ no occurrence of $\alpha$ within this formula is free, so leave it unchanged. Otherwise retain the binder and substitute freely in $\psi$, which gives a formula by induction. These cases replace exactly the specified free occurrences and prove well-formedness. Variables of the inserted term may become bound, but that affects interpretation alone and does not invalidate the grammar.
