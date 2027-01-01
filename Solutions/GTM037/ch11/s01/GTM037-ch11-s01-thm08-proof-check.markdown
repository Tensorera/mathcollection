# Theorem 11.8 — Soundness induction on proofs

**Label:** Theorem 11.8 (proof induction)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L117)

**Status:** Solved

Fix a model $\mathfrak A$ of $\Gamma$. Assume each logical axiom holds under all assignments. Induct on the lines of a formal proof from $\Gamma$. Premises hold by the choice of model, and logical axioms by assumption. If a line follows by detachment, both its antecedent and the implication hold at every assignment by induction, so its consequent does also. If a line is $\forall v_i\theta$ obtained by generalization, then $\theta$ holds under every assignment, in particular under $x_a^i$ for each $x$ and each $a\in A$. The universal clause therefore makes the new line true under every assignment. This proves soundness once the axiom instances have been verified. The equivalence anticipated at line 111 should distinguish $\vdash$ from $\models$.
