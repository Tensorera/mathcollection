# Theorem 24.19 — Equational completeness

**Label:** Theorem 24.19

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch24-equational-logic.tex#L277)

**Status:** Solved

Every identity valid in all models of $\Gamma$ remains valid under the rules of 24.17. Substitution changes the assignment, the common-right-side rule uses equality, and insertion into an operation uses functionality. This proves soundness.

For completeness define $s\sim t$ by **derivability** of $s=t$. The semantic relation in 24.14 cannot simply be substituted for this relation in the countermodel argument. By 24.18, $\sim$ is a congruence. In $B=Fr/{\sim}$ an assignment $v_i\mapsto[r_i]$ evaluates $t$ to $[t(r_i/v_i)]$ by term induction. Simultaneous substitution on a given equation is admissible by first renaming its finitely many variables to distinct fresh variables absent from all replacement terms, then substituting the replacements. Thus every equation of $\Gamma$ holds under every assignment in $B$. At $v_i\mapsto[v_i]$, an underivable equation has distinct values. This proves the converse by contraposition.
