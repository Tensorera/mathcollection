# Theorem 29.17. — Equality-free Craig interpolation

**Label:** Theorem 29.17.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s01-logic-without-equality.tex#L253)

**Status:** Solved

First there must be a common relation symbol. Otherwise take a model of $\varphi$ and a model of $\neg\psi$. By 29.16 enlarge them to a common cardinality and transport to one universe. Since the signatures used are disjoint their interpretations combine into a model of $\varphi\land\neg\psi$, a contradiction.

Here is a consequence of the stronger equality-free interpolation argument of Exercise 25.35. In a cut-free one-sided sequent proof partition the end sequent as $\neg\varphi\mid\psi$. The partition induction supplies a formula $C$ with $\models\neg\varphi\vee C$ and $\models\psi\vee\neg C$ using only predicates common to the two sides. For completeness, at complementary initial literals use the literal on the right when split, and falsity or truth when both are on the left or right respectively. Disjunction introduction retains the interpolant. Conjunction introduction combines the premise interpolants by disjunction on the left and conjunction on the right. Existential introduction retains it, and universal introduction binds its fresh eigenvariable existentially for a left principal formula and universally for a right one. Each rule preserves the two displayed validity requirements by its truth conditions. Structural rules merely retain the corresponding partition. No equality axiom is needed in the equality-free calculus. Close residual free parameters universally, since both end formulas are sentences. Temporary truth and falsity can be expressed by a tautology involving a common predicate and its negation. The resulting sentence $\chi$ satisfies both required implications and uses only common symbols.
