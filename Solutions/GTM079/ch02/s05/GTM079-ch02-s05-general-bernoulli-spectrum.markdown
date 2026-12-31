# §2.5 — two-sided (p₀, …, pₖ₋₁)-shift

**Label:** §2.5 — two-sided (p₀, …, pₖ₋₁)-shift

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s05-spectral-isomorphism.tex#L71-L79) · [Shift hypotheses](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s03-examples-of-measure-preserving-transformations.tex#L24)

Choose an orthonormal basis $e_0=1,e_1,\ldots,e_{k-1}$ of the single-coordinate $L^2(Y,p)$. The positive coordinate weights give dimension $k$, and $k\ge2$. For a finitely supported function $a:\mathbb Z\to\{0,\ldots,k-1\}$ define $G_a(x)=\prod_{j:a(j)\ne0}e_{a(j)}(x_j)$.

For any two patterns, independence factors their inner product over the union of their supports. Each factor is a single-coordinate inner product, hence their product equals one for identical patterns and zero otherwise. Patterns supported in a fixed finite $D$ give $k^{|D|}$ orthonormal vectors in the $k^{|D|}$-dimensional coordinate space. Taking all finite $D$ proves completeness by cylinder density.

The zero pattern gives the constant function. Every nonzero pattern is a unique translate of a pattern whose support has minimum zero. There are countably infinitely many normalized patterns, since arbitrary finite lengths occur and there are only finitely many choices on each finite interval. Enumerate their functions as $f_j$, $j\ge1$. The shift translates the pattern by one, so the family of all integer iterates of these functions together with $1$ is exactly the orthonormal basis above. This proves countable Lebesgue spectrum.
