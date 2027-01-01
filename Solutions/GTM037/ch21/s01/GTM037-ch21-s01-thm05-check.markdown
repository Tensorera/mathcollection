# Theorem 21.5 — Cantor's theorem on countable dense orders

**Label:** Theorem 21.5

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L43)

**Status:** Solved

Enumerate the two orders without repetitions as $a_0,a_1,\ldots$ and $b_0,b_1,\ldots$. Starting with the empty map, construct an increasing sequence of finite order isomorphisms between finite subsets.

At an even stage choose the first $a_i$ outside the domain. Its position among the finitely many selected elements determines a gap between consecutive selected points or an unbounded end interval. The corresponding interval in the target contains a fresh point by density and the absence of endpoints. Assign that point to $a_i$. This preserves and reflects all comparisons. At an odd stage perform the same construction on the inverse map using the first $b_j$ outside the range.

The union is a function because all extensions agree with their predecessors. Every source element eventually enters the domain and every target element eventually enters the range. Any two matched pairs occur together at a finite stage, so order is preserved and reflected. The union is the desired isomorphism.
