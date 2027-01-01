# Theorem 11.8 — Replacement lemma (5')

**Label:** Theorem 11.8 (5')

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L142)

**Status:** Solved

Fix an assignment $x$ at which $\sigma$ and $\tau$ have the same value. Induct on the term $\rho$ containing the selected occurrence. If that occurrence is the entire term, the desired equality is the hypothesis. Otherwise $\rho=O\rho_0\cdots\rho_{m-1}$ and the occurrence lies in one argument, say $\rho_j$. By induction that argument retains its value after replacement, and every other argument is unchanged. Functionality of $O^{\mathfrak A}$ gives equality of the composite values.

For an atomic formula apply this conclusion to the affected argument term. The tuple presented to the relation, or the pair compared by equality, is unchanged. Thus the original and modified atom have equal truth values whenever $\sigma=\tau$ holds, proving the asserted logical validity of axiom (5).
