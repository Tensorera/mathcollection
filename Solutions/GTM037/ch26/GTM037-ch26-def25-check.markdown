# Definition 26.25(iii) — Effective first-order syntax

**Label:** Definition 26.25(iii)

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch26-elementary-classes-and-elementary-equivalence.tex#L776)

**Status:** Solved

Use the fixed universal numbering on its finite relational reducts. A finite string can be parsed recursively, checking the arity and kind of each symbol, the formation rules, and absence of free variables. A successful parse uses only finitely many relation symbols, so the union of the sentence-code sets over these reducts is recursive. Gödel coding is injective. Prefixing negation and forming a parenthesized conjunction are recursive operations on codes, extended by a fixed default on malformed inputs. Their model classes are respectively the complement and the intersection by first-order semantics. These operations are independent of the finite reduct. The underlying general logic has the closure properties verified in 26.19. To meet the uniqueness requirement for $h$ outside the universal reducts, fix one numbering per signature throughout, rather than varying it between occurrences of that signature.
