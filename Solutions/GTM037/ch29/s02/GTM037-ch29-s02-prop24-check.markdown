# Proposition 29.24. — Correctness of the choice translation

**Label:** Proposition 29.24.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s02-the-hilbert-epsilon-operator.tex#L58)

**Status:** Solved

Induct simultaneously on terms and formulas. Variables have their assigned values, and original operations, including constants, have unchanged interpretations. Applying the induction hypothesis to their arguments gives equality of term values. For $\varepsilon v_i\varphi$, the translated term applies the designated Skolem function to the ordered list of remaining free-variable values. By 29.23 this returns the choice from $\{a:(A,f)\models\varphi[x_a^i]\}$ when nonempty and $O^A$ otherwise. This is precisely the original term value. The induction hypothesis on the matrix identifies the same set in the translated structure.

For equations the term assertions give equal truth values, and for relation atoms the original relations are unchanged. Negation, disjunction and conjunction preserve equivalence by their truth tables. A universal quantifier tests the same elements in the common universe, and the induction hypothesis applies to each modified assignment. This proves both claims for every expression.
