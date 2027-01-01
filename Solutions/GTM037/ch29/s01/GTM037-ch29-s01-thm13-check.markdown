# Theorem 29.13. — Undecidability at every arity at least two

**Label:** Theorem 29.13.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s01-logic-without-equality.tex#L219)

**Status:** Solved

Fix an $r$-ary predicate $R$ with $r\ge2$. Replace a binary atom $S(x,y)$ by $R(x,y,y,\ldots,y)$ with $r$ arguments, leaving connectives and quantifiers unchanged. Every target structure induces a binary relation by this formula, so induction shows that a valid binary sentence has valid translation. Conversely every binary relation on a domain can be recovered this way by interpreting $R(a_0,\ldots,a_{r-1})$ as $S(a_0,a_1)$ and interpreting unused symbols arbitrarily. Thus countermodels also transfer. This effective reduction from 29.12 proves undecidability.
