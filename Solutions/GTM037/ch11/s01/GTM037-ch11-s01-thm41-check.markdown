# Theorem 11.41. — Truth in the term structure

**Label:** Theorem 11.41.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L819)

**Status:** Solved

Given a propositional truth valuation $f$, take the domain to be all terms, including variables, interpret each operation by formal term construction, and interpret $R$ by the tuples $(t_0,\ldots,t_{m-1})$ for which $f(Rt_0\cdots t_{m-1})=1$. Assign $v_i$ the one-symbol term $v_i$. Term induction shows that each term evaluates to itself: this holds for variable leaves and follows for a composite by the definition of its operation.

Consequently a relation atom is true precisely when its value under $f$ is $1$. Induction through negation, disjunction and conjunction preserves this equivalence for every equality-free quantifier-free formula. If the proposed formula were not a tautology, a valuation assigning zero would therefore produce a structure and assignment falsifying it. This contradicts validity. Equality must be excluded because its interpretation cannot be chosen independently by the valuation.
