# V§1 Theorem 1.20, induction for disjunctive and conjunctive forms

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s01-first-order-languages-first-order-structures-and-satisfaction.tex#L451-L473)

**Label:** V§1 Theorem 1.20, induction for disjunctive and conjunctive forms

**Status:** Solved

First eliminate implications by $P\to Q\sim\neg P\vee Q$ and biconditionals by the conjunction of the two implications. These replacements preserve logical equivalence by Lemmas 1.12 and 1.15. Induct on the resulting formula built from atoms, negation, conjunction and disjunction, constructing both normal forms simultaneously.

An atom is already a one-literal clause and a one-literal conjunction, so serves as both forms. If the formula is $\neg P$, negate the conjunctive form of $P$ to get a disjunction of conjunctions of negated literals by De Morgan's laws. Remove double negations. Negating the disjunctive form of $P$ in the same way gives conjunctive form.

For $P\wedge Q$, concatenate the clauses of the two conjunctive forms. If the respective disjunctive forms are $\bigvee_i C_i$ and $\bigvee_j D_j$ with $C_i,D_j$ conjunctions of literals, the disjunctive form is $\bigvee_{i,j}(C_i\wedge D_j)$. Indeed a satisfying assignment chooses one true conjunction on each side, and conversely any such pair suffices.

For $P\vee Q$, concatenate the lists of conjunctions of their disjunctive forms. If their conjunctive forms are $\bigwedge_i C_i$ and $\bigwedge_j D_j$ with $C_i,D_j$ clauses, take $\bigwedge_{i,j}(C_i\vee D_j)$. This fails precisely when some clause from each side fails, equivalent to failure of both original conjunctive forms. All lists are finite and the construction introduces no quantifiers. This proves both assertions.
