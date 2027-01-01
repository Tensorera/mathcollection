# Theorem 30.5 — Uniqueness of the compositional truth set

**Label:** Theorem 30.5. — conditions (1)–(5)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s01-monadic-second-order-logic.tex#L43)

**Status:** Solved

Ground-term induction proves that the recursive evaluator gives the standard interpretation of every closed term. This establishes (1) for actual truth. Conditions (2)–(4) are exactly the Boolean semantic clauses. For (5), substitution of a closed numeral gives the same truth value as assigning its denotation to the variable, and these denotations exhaust $\omega$.

Let $A$ satisfy the five clauses and $B$ be the actual truth set. They agree on equations by (1). If they agree through depth $d$, then (2)–(4) force agreement on Boolean combinations of depth $d+1$. For a universal sentence of depth $d+1$, all its closed numeral instances have depth $d$, regardless of their term lengths. The induction hypothesis gives agreement on every instance, and (5) gives agreement on the universal sentence. This proves $A=B$.
