# V§1 Lemma 1.15, remaining connective and existential cases

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s01-first-order-languages-first-order-structures-and-satisfaction.tex#L375-L399)

**Label:** V§1 Lemma 1.15, remaining connective and existential cases

**Status:** Solved

Use induction on the number of connectives and quantifiers in the surrounding formula. A replacement of the whole formula is valid by hypothesis, which also handles the atomic base case. For a proper occurrence, the induction hypothesis gives equivalence of the immediate constituent containing it before and after replacement, under every assignment.

For negation, equal truth values have equal negations. For conjunction, disjunction, implication and biconditional, the unchanged constituent keeps its truth value and the changed constituent has the same truth value as before. Each connective is a fixed function of these two truth values, so the whole formula is unchanged in truth value regardless of which side contains the occurrence.

For $\exists x\Psi$ fix the assignments to the other variables. The induction hypothesis applied to every extension $x=a$ shows that the set of witnesses for the old matrix equals the set for the new matrix. Their nonemptiness is equivalent, proving the existential case. The same equality of witness sets proves the universal case by testing whether the set is the whole universe. This completes the induction.
