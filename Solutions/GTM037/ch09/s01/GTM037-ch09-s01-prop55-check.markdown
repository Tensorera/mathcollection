# Proposition 9.55.

**Label:** Proposition 9.55.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch09-chapter-9-boolean-algebra.tex#L877) · [Definition 9.54](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch09-chapter-9-boolean-algebra.tex#L871)

**Status:** Solved

By soundness and completeness, $\varphi\equiv_\Gamma\psi$ means that every model of $\Gamma$ gives $\varphi$ and $\psi$ equal truth values.

**(i)** Equality of these values in every model is reflexive, symmetric and transitive. Thus the relation is an equivalence relation, including the case of no models, when it is universal.

**(ii)** Complementing equal truth values gives equal truth values of the negations.

**(iii)** If both pairs of operands have equal values in each model, applying the same two-place truth function to them yields equal values. This proves the two assertions for disjunction and conjunction.

**(iv)** Every contradiction $\varphi\wedge\neg\varphi$ has value zero in every model, independently of $\varphi$. Every excluded middle $\varphi\vee\neg\varphi$ has value one. Hence each of the two displayed pairs belongs to the equivalence relation.
