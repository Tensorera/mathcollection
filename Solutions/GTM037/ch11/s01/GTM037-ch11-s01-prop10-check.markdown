# Proposition 11.10. — Eliminating quantifiers over a rich set

**Label:** Proposition 11.10.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L162)

**Status:** Solved

Induct on the number of quantifiers of a sentence, with formula length as a secondary induction parameter. A quantifier-free sentence already suffices. For a Boolean combination its immediate constituents are sentences, and replacing them by their inductively obtained quantifier-free equivalents preserves provable equivalence by propositional logic.

For a sentence $\exists\alpha\theta$, richness supplies a constant $c$ such that $\Gamma\vdash\exists\alpha\theta\to\theta[c/\alpha]$. The converse is 10.67, since a constant cannot be captured. The instance is a sentence with one fewer quantifier and induction applies. For $\forall\alpha\theta$, apply richness to $\exists\alpha\neg\theta$. Its equivalence to $\neg\theta[c/\alpha]$ gives, on negating and using quantifier duality, $\Gamma\vdash\forall\alpha\theta\leftrightarrow\theta[c/\alpha]$. Apply induction again. This induction on complexity also covers the fact that a substituted instance need not literally be a subformula.
