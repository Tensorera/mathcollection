# §5.6 Examples (2) — Automorphisms of the n-torus

**Label:** §5.6 Examples (2) — Automorphisms of the n-torus

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-expansive-homeomorphisms.tex#L198-L204)

Write $M=[A]\in GL(n,\mathbb Z)$ and use the Euclidean quotient metric. An invertible real linear operator is expansive exactly when no nonzero vector has a bounded bilateral orbit. Indeed a bounded orbit can be scaled into any prescribed ball, and otherwise every nonzero difference eventually exceeds any fixed bound in one of the two time directions.

If $M$ has a nonzero bounded orbit, scale its initial vector to be nonzero, shorter than one, and to have all iterates arbitrarily small. Its torus class and zero then violate expansiveness. Conversely choose $c>0$ with $2c<1$ and $(\|M\|+1)c<1$. If torus points stay within $c$ at every integer time, choose representatives $v_j$ of their time-$j$ differences with $\|v_j\|\le c$. Then $Mv_j-v_{j+1}$ is an integer vector of norm less than one, hence zero. Thus $v_j=M^jv_0$ is bounded. If the linear map is expansive then $v_0=0$ and the torus points agree.

Complexification preserves existence of a nonzero bounded bilateral orbit, since real and imaginary parts of a bounded complex orbit are bounded and at least one initial part is nonzero. A change of basis preserves boundedness in finite dimension. In Jordan form a unit-modulus eigenvalue gives a bounded eigenvector orbit. If all eigenvalues have modulus different from one, split into stable and unstable generalized eigenspaces. On the stable space positive powers tend to zero, and on the unstable space negative powers tend to zero, since exponential decay dominates the polynomial factors of a Jordan block. A bounded bilateral orbit must have zero stable component by applying positive powers to its bounded negative iterates, and zero unstable component by the reverse argument. This proves the criterion.

Finally choose half-open coordinate rectangles forming a finite Borel partition of mesh below an expansive constant, using sufficiently fine equal subdivisions of a fundamental cube. Their Euclidean diameters are below the same constant if the side length is below $c/\sqrt n$. Theorem 5.25 makes this a measure-theoretic generator for every invariant probability.
