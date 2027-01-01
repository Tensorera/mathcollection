# Proposition 29.10. — Simulating equality by a congruence

**Label:** Proposition 29.10.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s01-logic-without-equality.tex#L140)

**Status:** Solved

The forward implication as printed is false when $\Gamma$ uses predicates absent from $\varphi$. For instance let $\Gamma=\{\exists x\,R(x),\exists x\,\neg R(x)\}$ and $\varphi=\exists x\exists y\,\neg(x=y)$. Genuine equality gives the consequence. On two points interpret $R$ as a singleton and the replacement equality relation as universal. It is an equivalence relation satisfying $E\{\varphi\}$, since $R$ does not occur in $\varphi$, but the translated $\varphi$ fails.

The corrected assertion uses congruence axioms for all predicates occurring in $\Gamma\cup\{\varphi\}$, or assumes the predicates of $\Gamma$ already occur in $\varphi$. In an equality-free model of these axioms the designated relation $E$ is an equivalence. Interpret each relevant relation on equivalence classes by its value on representatives. Congruence and symmetry make this well defined. The quotient map is a two-way homomorphism, including the replacement relation interpreted as identity on the quotient. By 29.8 all the translated formulas agree with their quotient interpretations, and by 29.9 the quotient uses genuine equality. Thus the original semantic consequence implies the corrected translated one. Conversely any genuine model expands by the diagonal, which satisfies every congruence axiom. The translated consequence therefore implies the original one, even under the printed weaker antecedent.
