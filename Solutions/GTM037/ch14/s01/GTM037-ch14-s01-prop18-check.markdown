# Proposition 14.18 — Axiomatizations and omega-consistency

**Label:** Proposition 14.18

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L453)

**Status:** Solved

**(i)** The seven sentences 14.17(i)(a)–(g) form a finite axiomatization of $Q$ by its definition.

**(ii)** The six fixed noninduction axioms of $P$ are decidable as a finite set. For the induction instances, parse the candidate sentence after removing its universal closure. The consequent $\forall v_0\psi$ identifies the proposed induction formula. Reconstruct the base and step by effective capture-avoiding substitution, form the specified universal closure, and compare the resulting word with the input. There are only finitely many candidate initial prefixes to remove, so the schema is recursive. This gives a recursive axiom set for $P$.

**(iii)** Standard arithmetic satisfies all seven axioms of $Q$ and each induction instance of $P$, since induction on the natural numbers holds for the subset defined by any formula with any fixed parameters. It models $N$ by definition. For each of these theories, if all numeral instances of a unary formula belong to it, then the standard model satisfies the formula at every natural number. It therefore falsifies the existential counterexample sentence, which consequently cannot belong to the theory. This is $\omega$-consistency.
