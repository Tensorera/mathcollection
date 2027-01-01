# Theorem 29.2. — Model existence without equality

**Label:** Theorem 29.2.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s01-logic-without-equality.tex#L41)

**Status:** Solved

Let $\kappa=|\operatorname{Fmla}_L|=|C|$. In the rich language enumerate all sentences and all requests to instantiate a universal sentence at a specified name. There are $\kappa$ tasks. Schedule every task cofinally often in $\kappa$ stages, possible by partitioning $\kappa$ into $\kappa$ subsets of size $\kappa$. Start with $\Gamma$. Whenever a sentence already present is processed, apply the appropriate consistency-family clause to add its negation-normal-form consequence, both conjuncts successively, one permitted disjunct, a requested universal instance or a permitted existential witness. For atomic literals no addition is needed. Here the corrupted notation in (C2) means the usual one-step negation reduction. At limits below $\kappa$ take unions. At stage $\alpha<\kappa$ the support has size at most the original support plus $\aleph_0\cdot|\alpha|$ for infinite $\alpha$, and only finitely many names have been added at finite stages. Thus the support stays below $\kappa$, and (C7) applies.

The final union $H$ contains no opposite literals by (C1), since both would occur together at a stage. Repetition of tasks ensures all decomposition and witness conditions. On universe $C$ interpret each added name by itself and put $R(\bar c)$ in the interpretation of $R$ precisely when the positive atom belongs to $H$. Positive atoms are then true and negative atoms in $H$ are true by consistency. Induction on formulas in negation normal form uses both conjuncts, the chosen disjunct, all universal instances and the chosen existential witness. The negation reductions give the same result for arbitrary sentences. Hence the structure satisfies $H$ and therefore $\Gamma$. No quotient is needed, and the universe has size exactly $\kappa$.
