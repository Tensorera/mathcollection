# Definition 15.7 — Enumerating finite countermodels (*)

**Label:** Definition 15.7 (*)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L10)

**Status:** Solved

Let $T$ be axiomatized by the finite sentence set $F$. Dovetail over all sentence codes $\sigma$ and all positive domain sizes $n$. For each pair use the finite vocabulary of $F\cup\{\sigma\}$. Enumerate every interpretation of its relation symbols by finite Boolean tables and of its operation symbols by finite function tables on $\{0,\ldots,n-1\}$. This is a finite search for each pair. Evaluate the sentences recursively using finite quantifier loops. Output the code of $\sigma$ whenever a table satisfies $F$ and falsifies $\sigma$.

Every successful table extends to the full language by giving unused relations empty interpretations and unused functions a fixed constant value. Conversely any finite countermodel can be renamed onto a finite initial segment and restricted to the relevant vocabulary, so its sentence is eventually output. This proves recursive enumerability even if the full language has infinitely many nonlogical symbols. Only the finite vocabulary of each individual test is needed.
