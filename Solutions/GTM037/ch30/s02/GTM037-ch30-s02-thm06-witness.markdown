# Theorem 30.6 — Moving an existential individual past a universal

**Label:** Theorem 30.6. — (5)–(6)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s02-second-order-logic.tex#L52)

**Status:** Solved

For (5), if $a$ witnesses $\exists x\forall y\psi$, take the unary relation $R=\{a\}$. Conversely any member of a nonempty $R$ satisfying $\forall x\forall y(Rx\to\psi)$ witnesses the original assertion.

For (6) write $\psi=Q\chi$ for the remaining prenex prefix and matrix. Rename its binders away from $x,y$ and the fresh $R,z$. With $x,y,z,R$ fixed, $Q(Rz\land(Rx\to\chi))$ is equivalent to $Rz\land(Rx\to Q\chi)$, by moving the independent tests through each quantifier over a nonempty range. Thus $\forall x\forall y\exists z$ applied to this formula requires $R$ nonempty and $\forall x\forall y(Rx\to Q\chi)$. Indeed any pair gives a member of $R$, and conversely one fixed member serves for every pair. Existential quantification of $R$ now gives exactly (5).
