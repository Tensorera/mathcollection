# Proposition 10.17 — Unique readability of formulas

**Label:** Proposition 10.17

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L309)

**Status:** Solved

Every formation rule contributes an initial symbol and one of the six indicated forms. Induction gives (i) and (ii). To verify (iii) and (iv), parse a prefix word with a list of required syntactic categories, initially one formula. For a required formula, equality creates two term requirements, a relation creates its arity many term requirements, negation creates one formula requirement, either binary connective creates two, and the universal quantifier creates a variable requirement followed by a formula requirement. A variable requirement accepts just one variable. A term requirement consumes a variable or an operation with its prescribed term arguments. Always process the first outstanding requirement before the others.

Distinct symbol classes and fixed arities make every step deterministic. Induction on formation proves that each well-formed constituent consumes exactly its own requirement and leaves the subsequent requirements untouched, finishing its own requirement only at its last symbol. The initial list therefore becomes empty precisely at the end of a formula. A proper prefix cannot be a formula. The sequence of requirements also determines all constituent boundaries and the initial symbol determines the unique outer clause. This proves (iii) and (iv).
