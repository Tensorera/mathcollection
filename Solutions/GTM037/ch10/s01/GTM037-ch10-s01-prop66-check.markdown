# Proposition 10.66 — Quantifier dualities

**Label:** Proposition 10.66

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L1186)

**Status:** Solved

Use $\exists\alpha\theta=\neg\forall\alpha\neg\theta$. The two implications between $\varphi$ and $\neg\neg\varphi$ are tautologies. Generalize each on $\alpha$ and use universal implication distribution to obtain $\vdash\forall\alpha\varphi\leftrightarrow\forall\alpha\neg\neg\varphi$.

(i) Negating equivalent formulas preserves equivalence by propositional logic. Thus $\neg\forall\alpha\varphi$ is provably equivalent to $\neg\forall\alpha\neg\neg\varphi$, which expands $\exists\alpha\neg\varphi$.

(ii) The right side $\neg\exists\alpha\varphi$ expands to $\neg\neg\forall\alpha\neg\varphi$, equivalent by double negation to the left side.

(iii) Negate both sides of (i) and eliminate double negation on the left. This gives $\vdash\forall\alpha\varphi\leftrightarrow\neg\exists\alpha\neg\varphi$.
