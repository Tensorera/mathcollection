# V§3 Theorem 3.5, verification of the block-coordinate isomorphism

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s03-principal-congruence-formulas.tex#L228-L264)

**Label:** V§3 Theorem 3.5, verification of the block-coordinate isomorphism

**Status:** Solved

Within each family of coordinates of type $A_i$, partition by the quadruple of values of $a,b,c,d$. There are at most $|A_i|^4$ blocks. Let $C$ consist of the tuples constant on each block. It is a subuniverse because all factors in a block have identical operations, so applying an operation to block-constant tuples gives another such tuple.

Select one representative per block. The map $\alpha$ restricting to those representatives is a homomorphism by coordinatewise evaluation. It is injective since a block-constant tuple is determined by its selected values. Given any tuple of selected values, copying each value to its entire block supplies a preimage in $C$. This copying is also an operation-preserving map, so it is the inverse isomorphism.

For completeness, restriction followed by copying defines a retraction $B\to C$ fixing $a,b,c,d$. A principal congruence formula is an existential conjunction of equations. Applying the retraction to each witness preserves every equation and fixes the four parameters. This justifies the assertion that the witnesses may be taken block-constant and gives the desired instance on the product of selected factors.
