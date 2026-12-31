# Lemma 10.20. — Extension of a finite truth assignment

**Label:** Lemma 10.20.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L400)

**Status:** Solved

Let $S$ be the subformulas of the given formula and $f$ the proposed assignment on $S$ satisfying the Boolean truth clauses. Define $h$ globally by 10.18, copying $f$ on atomic and universally quantified members of $S$, assigning zero to the remaining atomic and universally quantified formulas, and using the ordinary Boolean operations for negation, disjunction and conjunction. Universal formulas are independent inputs for this propositional notion of truth valuation.

Induct on the length of $\psi\in S$. In the atomic and universal cases equality $h\psi=f\psi$ holds by definition. In the negation case the body belongs to $S$ and has equal values by induction, so both complements agree. In each binary case both children belong to $S$ and have equal values, hence their joins or meets agree. Thus $h|S=f$. If the original formula is tautological its value under $h$, and therefore under $f$, is $1$. Conversely every global valuation restricts to an admissible assignment on $S$, giving the reverse implication.
