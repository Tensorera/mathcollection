# Theorem 11.12 — Truth lemma (4)

**Label:** Theorem 11.12 (4)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch11-some-basic-results-of-first-order-logic.tex#L241)

**Status:** Solved

Induct on quantifier count and then Boolean complexity for sentences. Closed equalities are true exactly when their terms represent the same class, equivalently when their equality is provable from $\Gamma$. Closed relation atoms satisfy the same assertion by the definition of the quotient relations and (1).

Completeness and consistency of $\Gamma$ imply that exactly one of $A,\neg A$ is provable for each sentence $A$. Hence provability respects negation according to the Boolean truth table. A conjunction is provable exactly when both conjuncts are. A disjunction is provable when either disjunct is, and if neither is provable then both negations are provable, contradicting provability of the disjunction. These observations give all Boolean steps.

If $\Gamma\vdash\forall v_i\psi$, specification gives each closed instance $\psi[t/v_i]$. The induction hypothesis and (3) make the body true at every element $[t]$, proving the universal sentence true. Conversely if it is true, richness applied to $\exists v_i\neg\psi$ gives a constant $c$ with $\Gamma\vdash\psi[c/v_i]\to\forall v_i\psi$ by contraposition and duality. The instance is true, hence provable by induction. Detachment proves the universal sentence. This establishes the truth lemma and in particular that the structure models every member of $\Gamma$.
