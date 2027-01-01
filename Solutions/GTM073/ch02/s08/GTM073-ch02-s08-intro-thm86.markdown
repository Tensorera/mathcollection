# Theorem 8.6.

**Label:** Theorem 8.6.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s07-ss08-cardinal-numbers.tex#L57-L91)

Use disjoint tagged copies of $A$ and $B$ so that the two sides are distinguishable. Draw arrows $a\to f(a)$ and $b\to g(b)$. Each vertex has one outgoing arrow and at most one incoming arrow by injectivity. Starting at any vertex and following incoming arrows backwards therefore gives a uniquely determined history. Either it stops on side $A$, stops on side $B$, or continues indefinitely, including the possibility of a cycle. Count a parentless vertex itself as the terminating ancestor. These mutually exclusive possibilities partition each side into the three sets of the sketch.

Along an arrow, the history of the target begins with the source and continues with its history, so both endpoints have the same type. Each vertex of $B_1$ or $B_3$ has a parent in $A$ of its own type, since a parentless vertex in $B$ would have type 2. Consequently $f:A_i\to B_i$ is onto for $i=1,3$, and it is injective by hypothesis. Similarly every vertex of $A_2$ has a parent in $B_2$, so $g:B_2\to A_2$ is bijective. Combining the two restrictions of $f$ with the inverse of this restriction of $g$ gives a bijection from the partition of $A$ onto the corresponding partition of $B$.
