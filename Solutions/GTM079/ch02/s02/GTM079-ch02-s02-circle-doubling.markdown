# §2.2 (1)

**Label:** §2.2 (1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s02-isomorphism-of-measure-preserving-transformations.tex#L4-L10)

The map $\phi(x)=e^{2\pi ix}$ is injective on $[0,1)$ since two arguments with the same exponential differ by an integer. Every circle point has exactly one argument in this interval. The map is continuous and its inverse is the normalized argument with the cut at $1$, which is Borel measurable.

The half-open arcs $\phi([a,b))$ for $0\le a<b\le1$ comprise a generating semi-algebra together with the empty set. Their normalized Haar measures are $b-a$, as follows first for rational endpoints by partition into congruent arcs and then for arbitrary endpoints by approximation. Their preimages have Lebesgue measure $b-a$. Uniqueness on the generating class proves measure preservation and the measurable inverse then preserves measure too.

Finally $\phi(Sx)=e^{2\pi i(2x\bmod1)}=(e^{2\pi ix})^2=T\phi(x)$. Thus the systems are isomorphic on their entire spaces.
