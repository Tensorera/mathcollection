# Theorem 11.12 — Substitution in formulas (3)

**Label:** Theorem 11.12 (3)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L220)

**Status:** Solved

Use the assignment $x_i=[\sigma_i]$. For an equality atom, (2) gives the values of both terms as the classes of their substituted closed terms. By (1) these are exactly their values in the substituted sentence. For a relation atom the same calculation gives the identical argument tuple. Negation, conjunction and disjunction preserve the equivalence by the truth clauses.

For $\forall v_i\psi$, every domain element has the form $[t]$ for a closed term $t$. Put $\sigma^{(t)}_i=t$ and leave all other entries unchanged. By induction, satisfaction of $\psi$ at $x^i_{[t]}$ is equivalent to satisfaction of $S_{\sigma^{(t)}}\psi$. This last expression is obtained by substituting $t$ for the remaining free $v_i$ in the body of $S_\sigma(\forall v_i\psi)$. Closed substitutions cannot capture variables. Quantifying over all classes $[t]$ therefore gives exactly the truth condition of that substituted universal sentence. This proves (3).
