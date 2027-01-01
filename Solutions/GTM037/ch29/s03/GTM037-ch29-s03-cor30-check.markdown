# Corollary 29.30. — Enumerating many-sorted validities

**Label:** Corollary 29.30.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch29-s03-many-sorted-logic.tex#L77)

**Status:** Solved

Under the effective syntax and Gödel numbering implicit in the statement, enumerate sorted sentences and compute their guarded first-order translations. The sort nonemptiness and operation closure axioms of $\Gamma$ are effectively enumerable from the signature. Dovetail first-order proof searches from $\Gamma$ for all the translations, outputting a sorted sentence's code once its translation is proved. By first-order soundness and 29.29 every output is valid, and by first-order completeness every sorted validity eventually occurs. Equivalently one may use only the finite signature of each input sentence, since new sorts can be given nonempty domains and unused operations and relations can always be interpreted consistently with their ranks.
