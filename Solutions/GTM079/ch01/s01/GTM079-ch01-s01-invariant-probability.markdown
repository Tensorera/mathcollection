# §1.1 Examples (9)

**Label:** §1.1 Examples (9)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s03-examples-of-measure-preserving-transformations.tex#L46)

For a nonempty compact metric space choose $x\in X$ and define $\nu_n=n^{-1}\sum_{j=0}^{n-1}\delta_{T^jx}$. Weak compactness and metrizability of the probability measures on a compact metric space give a subsequence converging weakly to a probability $\nu$. For $f\in C(X)$,

```math
\int(f\circ T-f)\,d\nu_n=\frac{f(T^nx)-f(x)}n\longrightarrow0.
```

Continuity of $T$ permits passage to the subsequential limit for both functions. Equality of integrals of continuous functions identifies $T_*\nu=\nu$ by the Riesz representation theorem. A diffeomorphism of a nonempty compact smooth manifold meets these hypotheses.

The empty compact space, if allowed, admits no probability measure. The existence assertion requires nonemptiness.
