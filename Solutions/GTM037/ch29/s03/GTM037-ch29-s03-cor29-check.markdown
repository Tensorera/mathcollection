# Corollary 29.29. — Validity in the sorted translation

**Label:** Corollary 29.29.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s03-many-sorted-logic.tex#L73)

**Status:** Solved

If $\Gamma\models\varphi^*$, turn any sorted model into its ordinary expansion as in 29.28. This expansion satisfies $\Gamma$, so the truth equivalence gives $\varphi$ in the sorted model.

Conversely let $M\models\Gamma$. Use $P_s^M$ as the domain for sort $s$. The nonemptiness axioms give legitimate domains, and the closure axioms allow each operation to be restricted to its designated input and output sorts. Restrict each relation to its designated product of sorts. Formula induction as in 29.28 gives agreement between sorted truth and the guarded translation in $M$. Elements lying outside all sort predicates do not affect this assertion, because quantifiers are guarded and terms stay in their assigned sorts. Thus sorted validity implies $M\models\varphi^*$ for every such $M$.
