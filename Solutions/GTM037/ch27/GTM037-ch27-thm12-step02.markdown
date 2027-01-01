# Theorem 27.12, assertion (2) — A finite atomic cover

**Label:** (2)

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch27-types.tex#L216)

**Status:** Solved

Suppose a finite family $\Delta'$ of negated atoms has inconsistent conjunction over $\Gamma$. Then the formulas $\neg\varphi$ for $\varphi\in\Delta'$ cover every tuple in every model of $\Gamma$. For any $\psi$ put $D_\psi=\{\varphi\in\Delta':\Gamma\models\neg\varphi\to\psi\}$. The disjunction of $\neg\varphi$ over this subset implies $\psi$. Conversely a tuple satisfying $\psi$ lies in some covering atom. That atom decides $\psi$, and its realization with $\psi$ rules out the negative decision, so the corresponding index belongs to $D_\psi$. This proves equivalence. Represent the empty disjunction by a contradiction, for example the negation of the tautology added in $\Delta''$. The subset in the source display should be a separately named subset of $\Delta''$. There are at most $2^{|\Delta''|}$ possible resulting equivalence classes.
