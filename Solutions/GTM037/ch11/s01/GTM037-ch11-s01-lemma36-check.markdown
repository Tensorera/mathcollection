# Lemma 11.36. — Verifying the Skolem witness assignment

**Label:** Lemma 11.36.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L717)

**Status:** Solved

Fix an existential formula $\theta=\exists v_i\varphi$ and list its free variables in the specified order. For each tuple $\bar a$ of their values, the set $W_{\bar a}$ of possible witnesses for $v_i$ is independent of the remaining assignment coordinates by 11.6. Use the chosen choice function to select a member when this set is nonempty and a fixed domain element otherwise. This defines the total operation interpreting $S_\theta$, including a constant when the parameter tuple is empty.

At any assignment $x$ satisfying $\theta$, let $b$ be the selected witness. The Skolem term $\sigma$ has value $b$ in the expansion. Capture-avoiding substitution therefore gives $\mathfrak A'\models\varphi[\sigma/v_i][x]$ exactly when $\mathfrak A'\models\varphi[x_b^i]$. To verify this substitution identity, induct through terms and atomic formulas, then the Boolean operations. At a quantifier on $v_i$ substitution stops. At a different quantifier its variable has first been renamed away from the variables of $\sigma$, so varying that coordinate leaves the term value fixed. The identity follows. The selected witness makes its right side true, verifying the Skolem implication at every assignment.

Repeat the construction at successive primitive stages, retaining earlier interpretations. Each Skolem sentence belongs to some finite stage and remains true in the union by 11.15. The source should evaluate expressions involving the new Skolem term in $\mathfrak A'$, since the old structure does not yet interpret that term.
