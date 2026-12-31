# Theory of Types — Coding operation symbols in the frame reduction

**Label:** Theory of Types — restriction on operation symbols

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L149)

**Status:** Solved

For each nonindividual operation type $\sigma=(\sigma_0,\ldots,\sigma_m)$ add a separate first-order sort $U_\sigma$ of operation codes and an evaluation relation $E_\sigma(u,\bar x,y)$. Require nonempty sorts, correctly typed arguments, and exactly one $y$ for each operation code and input tuple. Require that two operation codes having the same values on every input are equal. Name the code of each operation constant by a constant of its sort. Individual constants can be named directly in the base sort.

Translate a term occurrence by a value formula, recursively introducing fresh variables for its arguments and using $E_\sigma$ to supply its result. Quantify operation variables over $U_\sigma$. In a frame use the actual functions as codes. Conversely, after decoding relation sorts extensionally, each code defines a function on the decoded input domains, with uniqueness and extensionality making the correspondence injective. Take the image of the operation sort as $F^\sigma$. This gives exactly the required independent operation ranges, without assuming that arbitrary function graphs already belong to a restricted relation range. Term induction and then formula induction prove the translation.
