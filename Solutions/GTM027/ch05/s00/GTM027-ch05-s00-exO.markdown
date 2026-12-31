# GTM027 · Chapter 5 · O

- **Statement:** [ch05-ex01-problems.tex, O](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch05-ex01-problems.tex)
- **Status:** Solved

(a) Use the stated existence of a digit expansion, allowing terminating forms. The suggested nonterminating convention would lose $2/3=0.2_3$, whose alternative starts with one. Map $x$ to $\sum_{n\ge0}2x_n3^{-n-1}$. Uniform convergence gives continuity, and at the first differing digit the leading difference exceeds the total possible tail. Surjectivity is the definition, hence compactness and Hausdorffness give a homeomorphism.

(b) Flipping an arbitrarily late bit proves accumulation. The compact image is closed, contained at stage $n$ in $2^n$ disjoint intervals of length $3^{-n}$ by fixing prefixes. Thus it contains no interval and its complement is open dense.

(c) On $A$ use identity. Else take the shortest prefix whose cylinder misses $A$ and map the whole cylinder to a fixed point of $A$ sharing its parent prefix. Closedness guarantees existence. This is locally constant outside and continuous on $A$ since every prefix shared with a point there is preserved.

(d) Use all indexed binary closed covers as in the question. For each bit tuple intersect the selected sides. Distinct points cannot survive together because complements of disjoint open neighborhoods give a cover excluding one or the other. Nonempty intersections define a surjection since each point permits choices throughout. Empty intersection is witnessed by finitely many coordinates by compactness, so the domain is closed. Likewise containment in an open set is witnessed finitely by covering its compact complement, proving continuity.

(e) For nonempty compact metric $X$ use a countable base from finite $1/n$ nets and rational radii. The pairs $\overline{U_n},X\setminus U_n$ suffice in (d) since for distinct points one has a basic neighborhood whose closure misses the other. Repeat terms if necessary. Compose with (c). The empty metric space cannot be an image of the nonempty cube.

(f) Shrink nonempty opens to cylinders. Among those specifying $n$ bits any finite disjoint collection has size at most $2^n$, since on the combined $m$ coordinates each occupies $2^{m-n}$ assignments. Sum over $n$.

(g) The one-point compactification of an uncountable discrete set has uncountably many disjoint singleton opens. Their inverse images under a continuous surjection would contradict (f).
