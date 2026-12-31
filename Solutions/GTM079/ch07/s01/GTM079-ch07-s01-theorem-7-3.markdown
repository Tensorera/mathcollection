# Theorem 7.3

**Label:** Theorem 7.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s02-remarks.tex#L114-L124)

Let $T$ be a homeomorphism of compact $X$. Applying a homeomorphism to every member of a cover preserves its minimum subcover cardinality because it preserves and reflects the covering property. For every $n\ge1$,

$T^{n-1}(\bigvee_{i=0}^{n-1}T^{-i}\alpha)=\bigvee_{i=0}^{n-1}T^{n-1-i}\alpha=\bigvee_{j=0}^{n-1}(T^{-1})^{-j}\alpha$.

The first equality uses bijectivity to commute images with intersections. The second reverses the indices. Accordingly the two finite-time cover entropies agree. Division by $n$ and passage to the limit give $h(T,\alpha)=h(T^{-1},\alpha)$ for every cover. Taking suprema proves $h(T)=h(T^{-1})$.

For the introductory noncompact qualification, Bowen's entropy of $T(x)=2x$ on the real line is $\log2$, whereas its inverse has entropy zero. Indeed the length-$n$ orbit metric for $T$ is $2^{n-1}|x-y|$. On $[0,1]$ a fixed-scale separated set therefore has cardinality of order $2^n$, and every compact subset lies in a bounded interval giving the same exponential upper bound. For $T^{-1}$ the orbit metric is simply $|x-y|$, so the corresponding fixed-scale cardinalities on each compact set are bounded independently of $n$. This illustrates why the compact hypothesis matters for the later metric definition.
