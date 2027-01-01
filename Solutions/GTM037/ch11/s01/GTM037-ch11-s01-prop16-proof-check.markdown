# Proposition 11.16 — Verification of translated proof lines

**Label:** Proposition 11.16 (translated proof)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L335)

**Status:** Solved

A structural induction shows that a term or formula containing only old symbols is fixed by the translation. In particular every premise in $\Gamma$ and the desired conclusion are fixed. Induct on the lines of the expanded-language proof. A translated logical axiom is a logical theorem by (1), and a translated premise is the same premise. Since the translation commutes with implication, a detachment step is preserved. Since it commutes with each universal quantifier, a generalization step is preserved as well. The fresh replacement variable was chosen outside the entire finite proof, so none of its occurrences introduces a clash with an original quantifier. Thus every translated line is an old-language consequence of $\Gamma$. The final line is the original old-language conclusion.
