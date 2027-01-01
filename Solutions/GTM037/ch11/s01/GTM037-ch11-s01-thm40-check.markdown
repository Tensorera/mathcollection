# Theorem 11.40. — Herbrand form and duality

**Label:** Theorem 11.40.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L787)

**Status:** Solved

**(i)** The quantifier-free matrix is retained. Each existential quantifier remains existential, and each universal quantifier is removed by a term substitution. Substitution in an existential prenex formula preserves that form after the necessary bound-variable renamings. Induction proves that the output is existential.

**(ii)** Let $\varphi^n$ denote prenex negation. It is equivalent to $\neg\varphi$ by successive quantifier dualities. For a quantifier-free matrix the asserted equivalence is double negation. At an existential step the induction hypothesis turns $\exists x\theta^H$ into $\exists x\neg(\theta^n)^s$, equivalent to $\neg\forall x(\theta^n)^s$. This is the desired negated Skolem form. At a universal step the Herbrand rule substitutes the same term $t$ that the Skolem rule assigns to $\exists x\theta^n$. The induction equivalence remains valid after the same capture-avoiding substitution on both sides, giving $\theta^H[t/x]\leftrightarrow\neg((\theta^n)^s[t/x])$. This proves (ii).

**(iii)** For a sentence, validity of $\varphi$ is equivalent to unsatisfiability of $\varphi^n$. Skolem equisatisfiability makes this equivalent to unsatisfiability of $(\varphi^n)^s$. By (ii) this is precisely validity of $\varphi^H$. For the equisatisfiability step one may apply the expansion construction successively to the fresh symbols needed by the particular quantified suffixes, retaining all symbols of the original sentence.
