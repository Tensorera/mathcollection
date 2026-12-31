# Proposition 11.15. — Expansions and reducts

**Label:** Proposition 11.15.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L299)

**Status:** Solved

**(i)** Old variables, logical symbols and nonlogical symbols retain their classes and arities. Induction on term and formula formation therefore preserves old terms and formulas. Their free occurrences are unchanged, so sentences remain sentences. Each logical axiom still satisfies its syntactic schema, including the occurrence restrictions. A propositional tautology stays tautological because every valuation in the larger language restricts to one on the old formulas.

**(ii)** Variables have the same assignment values in both structures. At an old operation symbol, induction gives equal argument values and the interpretations of the operation agree. This proves equality of term functions.

**(iii)** Equality and relation atoms agree by (ii) and equality of the old relations. The Boolean clauses preserve agreement. The quantifier clauses range over the same domain in both structures, so induction gives equality of satisfaction sets.

**(iv)** Apply (iii) to every member of $\Gamma$ and every assignment.

**(v)** A countermodel in the larger language gives a countermodel in the smaller one by reduct and (iii)–(iv). Conversely expand a smaller-language countermodel by fixing one domain element, interpreting every additional operation as the corresponding constant-valued function and every additional relation as empty. The domain is nonempty, and (iii)–(iv) preserve the counterexample. This proves equivalence of the two consequence relations.
