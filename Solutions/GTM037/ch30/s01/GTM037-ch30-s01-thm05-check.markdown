# Theorem 30.5. — Defining first-order arithmetic truth monadically

**Label:** Theorem 30.5.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s01-monadic-second-order-logic.tex#L20)

**Status:** Solved

Use a monadic variable $P$ on natural-number codes. Write $\operatorname{Sat}(P)$ for the assertion that $P$ contains only first-order sentence codes and, for every such code, membership obeys the following biconditionals. A ground equation belongs iff the recursively evaluated sides are equal. A negation belongs iff its immediate constituent does not belong. A conjunction belongs iff both constituents belong, and a disjunction iff at least one belongs. A universal closure $\forall v_i\theta$ belongs iff for every $n$ the code of $\theta[\bar n/v_i]$ belongs. The syntax, evaluation and substitution graphs are arithmetic, so these are finitely many first-order conditions with the predicate parameter $P$.

The actual set of true sentences supplies a witness by the semantic clauses and the fact that numerals name every natural number. Induction on logical depth shows that every witness agrees with actual truth, since numeral substitution adds no logical operators. Hence $\operatorname{Sent}(x)\land\exists P(\operatorname{Sat}(P)\land P(x))$ defines the required set. The free query variable must remain outside the scope of any binder using the same name in the truth clauses.
