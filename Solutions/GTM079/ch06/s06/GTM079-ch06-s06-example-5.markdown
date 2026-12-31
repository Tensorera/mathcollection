# §6.6 Examples (5)

**Label:** §6.6 Examples (5)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s06-examples.tex#L28)

For either index set, the independent product probability with symbol weights $p_i$ assigns a cylinder prescribing symbols $i_1,\ldots,i_r$ at distinct coordinates the mass $\prod_{j=1}^rp_{i_j}$. Pullback by the shift moves every prescribed coordinate one place to the right, preserving this product. Equality on cylinders gives invariance on the Borel sigma-algebra.

For a stochastic matrix $P$ and stationary row vector $pP=p$, assign a consecutive word $i_0\ldots i_r$ beginning at any permissible position mass $p_{i_0}p_{i_0i_1}\cdots p_{i_{r-1}i_r}$. Summing over a final symbol uses the row sums of $P$, and summing over an initial symbol uses stationarity. These consistency relations yield the Markov probability on either sequence space. The cylinder formula is independent of the starting position, proving shift invariance. When $p_{ij}=p_j$ it reduces to the independent product formula and $pP=p$ holds automatically.

Finally repeating any finite word periodically gives a periodic point. The uniform sum of point masses around its orbit is invariant, and distinct orbits give distinct atomic ergodic probabilities. Convex combinations supply further invariant examples.
