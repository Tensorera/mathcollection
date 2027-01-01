# Theorem 8.19

**Label:** Theorem 8.19

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s06-definition-of-measure-theoretic-entropy-using-the-metrics-d-n.tex#L12-L18)

The statement requires $0<\delta<1$. If $\delta\geq1$, the empty union already meets the mass requirement, making the logarithm undefined. Even a convention requiring one ball would give rate zero for a positive-entropy Bernoulli shift. Here is a proof for the valid range.

For the upper bound choose a finite partition $\xi$ of diameter below $\varepsilon$. By Shannon–McMillan–Breiman, for any $a>0$ the atoms of $\xi^n$ with mass at least $e^{-n(h_m(T,\xi)+a)}$ together eventually have mass greater than $1-\delta$. There are at most $e^{n(h_m(T,\xi)+a)}$ such atoms and one orbit ball covers each. Thus the limsup is at most $h_m(T)+a$.

For the lower bound fix a finite partition $\xi=\{C_1,\ldots,C_k\}$ with $k\geq2$, and choose $0<b<1/2$. Take compact cores $K_i\subset C_i$ whose omitted union has measure less than $b/4$. Choose $2\varepsilon$ smaller than the minimum distance between distinct nonempty cores. By the ergodic theorem, the set of points visiting the omitted remainder fewer than $bn/2$ times has measure tending to one. Intersect it with the set of points whose $n$-name atoms have mass at most $e^{-n(h_m(T,\xi)-a)}$. Shannon–McMillan–Breiman shows that the intersection $G_n$ also has measure tending to one.

Two points of $G_n$ in the same radius-$\varepsilon$ orbit ball have different names at fewer than $bn$ positions, since whenever both are in cores they occupy the same core. Consequently one such ball meets at most $\sum_{j\leq bn}\binom nj(k-1)^j$ names from $G_n$. The exponential rate of this sum is at most $H_2(b)+b\log(k-1)$, where $H_2(b)=-b\log b-(1-b)\log(1-b)$, by the binomial entropy bound. A family covering mass $1-\delta$ covers at least $(1-\delta)/2$ of $G_n$ for large $n$. Comparing the preceding bounds gives

$$\liminf_n n^{-1}\log r_n(\varepsilon,\delta,m)\geq h_m(T,\xi)-a-H_2(b)-b\log(k-1).$$

This holds at every smaller scale as well. Let the scale decrease to zero, then $a,b\downarrow0$, and take the supremum over finite partitions. Combining with the upper bound gives both limits, also when entropy is infinite.
