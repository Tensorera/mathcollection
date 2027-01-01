# §4.12 — Product of an exact and an invertible transformation

**Label:** §4.12 — Product of an exact and an invertible transformation

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s12-non-invertible-transformations.tex#L22)

Take a fair two-layer space. Conditional on layer $i\in\{0,1\}$ use independent bits $x_j$ with success probabilities $p_{i+j\bmod2}$, where $p_0=1/2$ and $p_1=1/3$. Set $S(i,x)=(1-i,\sigma x)$. This preserves the measure, and on each layer $S^2$ is an independent shift of identically distributed pairs, hence ergodic. Since $S$ exchanges layers it too is ergodic. The tail is exactly the layer algebra, by conditional independence of the bits on each layer.

In a product $R\times E$ with $R$ invertible and $E$ exact, the tail is precisely the $R$ coordinate. Indeed conditional expectations of simple tensors onto the $n$th image algebra converge to the first function times the integral of the second, and tensors are dense. Thus $R$ would have to be the fair two-point flip. Conditional preimage probabilities in that product depend only on the $E$ output, so their unordered vector has the same distribution on both output layers. In our system the vector is constantly $(1/2,1/2)$ on one output layer and $(1/3,2/3)$ on the other. A conjugacy carries conditional preimage measures to conditional preimage measures by uniqueness of disintegration and must carry tail atoms to tail atoms. This contradiction rules out the decomposition.
