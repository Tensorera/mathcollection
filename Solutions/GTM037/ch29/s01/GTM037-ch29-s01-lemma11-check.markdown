# Lemma 29.11. — Two binary relations without equality

**Label:** Lemma 29.11.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s01-logic-without-equality.tex#L154)

**Status:** Solved

Start with the undecidable first-order validity problem for one binary relation $R$ with equality from Chapter 16. Replace every equality atom of a sentence $\theta$ by a second binary predicate $E$. Form the implication whose antecedent says that $E$ is reflexive, symmetric and transitive and that $R$ is unchanged by replacing either argument by an $E$-equivalent element. Its consequent is the translated $\theta$. This transformation of finite syntax is effective.

If $\theta$ is valid, quotient any model of the antecedent by $E$. The relation $R$ descends to the quotient and the quotient map preserves and reflects the equality-free translation by 29.8. The translated sentence therefore holds. Conversely any countermodel of $\theta$ becomes a countermodel of the implication by interpreting $E$ as identity. This reduction uses no premises, so the missing-predicate problem in the general statement of 29.10 does not arise. A recursive validity test for the two-relation language would decide the original problem.
