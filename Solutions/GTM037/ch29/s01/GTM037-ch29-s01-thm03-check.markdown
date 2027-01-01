# Theorem 29.3. — Completeness construction without equality

**Label:** Theorem 29.3.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s01-logic-without-equality.tex#L82)

**Status:** Solved

Choose a rich expansion by $C$ and let $S$ consist of the equality-free syntactically consistent sets of sentences mentioning fewer than $|C|$ new names. The original $\Gamma$ belongs to $S$. A derivation of contradiction in the expanded language would use only finitely many fresh names, which can be replaced by fresh variables after renaming bound variables, giving an original-language contradiction.

Subsets preserve consistency, and opposite sentences violate it. Negation reductions, conjunction elimination and universal instantiation are derivable by the equality-free logical rules, so adjoining their consequences preserves consistency. For a disjunction at least one disjunct can be adjoined, since inconsistency of both alternatives would give both negations by deduction and contradict the disjunction. For an existential sentence choose a fresh name $c$. If adjoining its instance were inconsistent, deduction and generalization on the fresh name would give the universal negation, contradicting the existential sentence. All these additions preserve the support bound. An increasing union with the required support bound remains consistent because a proof uses finitely many premises. Thus 29.1 holds and 29.2 gives a model on $C$. Forgetting the auxiliary names gives the required size.
