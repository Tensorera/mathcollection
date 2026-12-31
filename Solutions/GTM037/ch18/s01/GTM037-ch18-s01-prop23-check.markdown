# Proposition 18.23. — Invariance under isomorphism

**Label:** Proposition 18.23.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch18-construction-of-models.tex#L384)

**Status:** Solved

For a variable the term identity is the definition of $f\circ x$. For constants it is preservation of nullary operations. If it holds for the arguments of an operation, preservation of that operation and the induction hypotheses give it for the compound term.

For equality of terms use the term identity and injectivity of $f$. For an atomic relation use the term identity and preservation and reflection of the relation. The Boolean clauses follow from their truth tables. For a quantified variable $v_j$, the assignment obtained by replacing $x_j$ with $a$ is carried to the assignment obtained by replacing $(f\circ x)_j$ with $f(a)$. Since $f$ is onto, the latter assignments range over every possible value in the target. The induction hypothesis therefore gives equivalence for universal and existential quantification. This proves both assertions.
