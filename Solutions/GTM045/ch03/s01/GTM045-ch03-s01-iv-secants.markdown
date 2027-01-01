# IV. Geometric probabilities. — Lines in a plane.

**Label:** IV. Geometric probabilities. — Lines in a plane.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-ss02-geometric-probabilities.tex#L37)

**Status:** Solved

Take signed $p$ and $0\le\theta<\pi$ to count each line once. For a circle centered at the origin of radius $R$, secants have $-R<p<R$, so their measure is $2\pi R$, the circumference. Counting the two intersections gives twice this value. Tangents have measure zero.

For a segment of direction angle $\alpha$ the projection width is $l|\cos(\theta-\alpha)|$, whose integral is $2l$. Add over polygonal edges with multiplicity. More generally for an arc parametrized by arc length $s$, the integral over $p$ of the number of intersections equals $\int|\gamma'(s)\cdot n_\theta|\,ds$ by one-dimensional change of variables on monotonicity intervals, or the one-dimensional area formula. Integrating in $\theta$ again gives $2l$. Almost every line meeting a closed convex boundary cuts it twice, so the unweighted measure is $l$. Secants of the inner curve are secants of the outer curve up to a null set. Normalizing on the latter family gives $l/l_0$.
