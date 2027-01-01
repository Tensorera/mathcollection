# §8.1 — Integrating an upper semicontinuous affine function over the ergodic decomposition

**Label:** §8.1 — Integrating an upper semicontinuous affine function over the ergodic decomposition

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s01-the-entropy-map.tex#L152)

Write $K=M(X,T)$ and let $\tau$ be the representing probability of $\mu$. We prove the assertion directly for any real-valued affine upper semicontinuous $F$ on this compact metrizable convex set. It is bounded above by compactness. It is also bounded below. Otherwise choose $x_j\in K$ with $F(x_j)\le-2^{2j}$ and form the barycenter $x=\sum_{j\ge1}2^{-j}x_j$ in $K$. If $M$ is an upper bound for $F$, affineness applied to the first $N$ terms and the normalized remaining barycenter gives $F(x)\le\sum_{j\le N}2^{-j}F(x_j)+2^{-N}M$, tending to minus infinity. This contradicts real-valuedness.

Choose a compatible convex metric on $K$, such as the sum of weighted absolute differences of continuous integration tests in Theorem 6.4. For each $n$ partition $K$ into finitely many Borel sets $B$ of diameter below $1/n$. On every positive-mass cell let $b_B$ be the barycenter of $\tau|_B/\tau(B)$, and set $b_n(y)=b_B$ for $y\in B$. The metric formula or its convexity gives $D(b_B,y)\le1/n$ for each $y\in B$. Ignore the finite union of null cells. Affineness gives $F(\mu)=\sum_B\tau(B)F(b_B)=\int F(b_n(y))\,d\tau(y)$. Upper semicontinuity and the reverse Fatou inequality yield $F(\mu)\le\int F(y)\,d\tau(y)$.

For the reverse inequality use the closed convex hypograph of $F$ intersected with $K\times[-C,C]$, where $|F|\le C$. The probability image of $\tau$ under $y\mapsto(y,F(y))$ is carried by this compact convex set. Its barycenter belongs to the set, since barycenters of probabilities on a compact convex set are limits of finite convex combinations. The barycenter is $(\mu,\int F\,d\tau)$, so $\int F\,d\tau\le F(\mu)$. Equality follows, and $\tau$ is carried by the ergodic measures as required.
