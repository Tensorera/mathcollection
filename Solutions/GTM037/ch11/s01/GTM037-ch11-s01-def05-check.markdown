# Definition 11.5 — Truth rules for defined connectives

**Label:** Definition 11.5 (defined connectives)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L83)

**Status:** Solved

Write $U=A^\omega$. Negation takes complement in $U$, conjunction takes intersection and disjunction takes union. Consequently $(\varphi\to\psi)^{\mathfrak A}=(U\setminus\varphi^{\mathfrak A})\cup\psi^{\mathfrak A}$. Membership at $x$ means that membership in the antecedent implies membership in the consequent. A biconditional holds precisely when the two membership statements have the same truth value.

For the existential quantifier, $x\in(\exists v_i\varphi)^{\mathfrak A}$ means $x\notin(\forall v_i\neg\varphi)^{\mathfrak A}$. By the universal clause this says that it is false that every $a\in A$ gives $x_a^i\notin\varphi^{\mathfrak A}$. Equivalently there exists $a\in A$ with $x_a^i\in\varphi^{\mathfrak A}$, as claimed.
