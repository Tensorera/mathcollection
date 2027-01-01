# Proposition 11.16 — Translation of a replaced term (2)

**Label:** Proposition 11.16 (2)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L329)

**Status:** Solved

Induct on the context of the selected occurrence in $\rho$. If the occurrence is the whole term, the translated pair is $\sigma^-,\tau^-$ with empty surrounding context. Otherwise the selected occurrence lies in one argument of an operation. If the operation is new, both translated composites are the same fresh variable $\alpha$, regardless of their arguments. If the operation is old, the other arguments have identical translations and the affected argument satisfies the induction hypothesis. Equality of its translations gives equality of the composites. Otherwise the surviving common context inside the argument, together with the old operation and the other arguments, gives the required common translated context. This accounts for every case.

Consequently a translated atomic equality-substitution axiom either has identical consequent atoms, making it a tautology, or remains an instance of the old equality-substitution axiom. If a new relation erases the whole atom the first alternative applies as well.
