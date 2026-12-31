# Proposition 15.13. — Finite extensions and decidability

**Label:** Proposition 15.13.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L118)

**Status:** Solved

Let $F$ be the finite set of extra axioms and $C=\bigwedge F$, with a fixed tautology for the empty conjunction. For every sentence $\theta$ in the common language,

$$\theta\in\Delta\iff\Gamma\cup F\models\theta\iff\Gamma\models C\to\theta\iff(C\to\theta)\in\Gamma.$$

The code of $C\to\theta$ is computable from that of $\theta$ because $C$ is fixed. A decision procedure for $\Gamma$ therefore decides $\Delta$. Taking the contrapositive proves the assertion.
