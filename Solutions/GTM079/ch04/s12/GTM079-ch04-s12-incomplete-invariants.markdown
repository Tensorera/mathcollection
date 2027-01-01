# §4.12 — Incompleteness of entropy, Jacobian and the decreasing sequence of σ-algebras

**Label:** §4.12 — Incompleteness of entropy, Jacobian and the decreasing sequence of σ-algebras

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s12-non-invertible-transformations.tex#L26)

Conjugacy transports the entire decreasing sequence by intertwining each pullback. For a counterexample use independent bits $x_j$ with $P(x_j=1)=p\in(0,1)\setminus\{1/2\}$ and an independent fair bit $z$. All bit sums are modulo two. Put $S(x,z)=(\sigma x,z+x_0)$ and $T(x,z)=(\sigma x,z+x_0+1)$. Both preserve the product law. Their squares coincide, and the $n$th outputs differ only by adding $n$ modulo two to the last bit. Thus their pullback algebras agree for every $n$, and the entropy power law gives equal entropies. Both Jacobians are $1/P(x_0=i)$ on branch $x_0=i$.

For exactness identify $S$ with the shift of the stationary chain $z_j=z+\sum_{i<j}x_i$. The inverse recovers $z=z_0$ and $x_j=z_{j+1}-z_j$. Its transition matrix has eigenvalues $1,1-2p$, so all rows of its powers converge to the fair distribution. By the Markov property the conditional expectations of a fixed initial cylinder given the future from $n$ converge uniformly to its probability (the reversed chain has the same matrix). Cylinder approximation proves trivial tail, hence exactness for both maps.

A conjugacy must preserve $x_0$ because the two Jacobian values are distinct, and intertwining forces it to preserve every $x_j$. On the remaining uniform two-point fibers it must be $(x,z)\mapsto(x,z+b(x))$. Intertwining implies $b(\sigma x)=b(x)+1$. This makes $b$ invariant under the ergodic squared independent shift, hence constant, a contradiction.
