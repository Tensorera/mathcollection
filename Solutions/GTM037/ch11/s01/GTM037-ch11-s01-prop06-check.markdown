# Proposition 11.6. — Dependence on free variables

**Label:** Proposition 11.6.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L97)

**Status:** Solved

For equality and relation atoms, assignments agreeing on their free variables give identical term values by 11.3, hence identical truth values. Negation preserves agreement, and in a binary connective agreement on the union of the free-variable sets permits induction on both children.

Suppose $\varphi=\forall v_i\psi$. Assignments $x,y$ agreeing on the free variables of $\varphi$ may differ on $v_i$. For each $a\in A$, however, $x_a^i$ and $y_a^i$ agree on every free variable of $\psi$. The induction hypothesis gives equivalent satisfaction for each $a$. Quantifying over the same domain proves the assertion for $\varphi$.

For a sentence agreement on the empty set is automatic. Thus either every assignment satisfies it or none does.
