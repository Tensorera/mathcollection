# Chapter 1, Section 5, (5.16)

**Label:** (5.16)

[Source, lines 185–187](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s05-infinitary-theories.tex#L185) · [Set theory primer](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s06-primer-on-set-theory.tex#L1)

**Status:** Solved

For infinite $M$, all singleton generators belong to $T_M$. Composition takes unions of a family of fewer than $M$ sets each of size less than $M$. Regularity is exactly the assertion that such unions have size less than $M$. Conversely every such union $\bigcup_{i\in I}B_i$ is obtained by composing the arrow from a singleton with value $I$ and the arrow $i\mapsto B_i$ into the power set of the ambient set. Thus closure implies the same regularity condition. For singular $M$ a cofinal family of $\operatorname{cf}(M)<M$ initial segments of $M$ explicitly violates closure.

For regular $M$, the algebra laws for $s:T_M X\to X$ are $s(\{x\})=x$ and $s(\bigcup\mathcal A)=s(\{s(A):A\in\mathcal A\})$ for the permitted families. Binary evaluation gives an idempotent commutative associative operation by applying the second law to the two decompositions of a triple. Its order is $x\le y$ iff $s(\{x,y\})=y$. For $a\in A$, flattening $\{\{a\},A\}$ shows $a\le s(A)$. If $y$ bounds a nonempty $A$, flatten the family $\{\{a,y\}:a\in A\}$ to get $s(A)\vee y=y$. For the empty set flatten $\{\varnothing,\{y\}\}$ to obtain the same result. Hence $s(A)=\sup A$. Conversely these suprema satisfy flattening since both sides have the same upper bounds. The homomorphism law says precisely that all suprema of size less than $M$ are preserved. The qualification of regularity is necessary for the indicated truncation to be a theory.
