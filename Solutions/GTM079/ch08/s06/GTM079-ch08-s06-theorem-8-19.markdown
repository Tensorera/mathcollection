# Theorem 8.19

**Label:** Theorem 8.19

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s06-definition-of-measure-theoretic-entropy-using-the-metrics-d-n.tex#L12-L18)

The statement requires $0<\delta<1$. If $\delta\geq1$, the empty union already meets the mass requirement, making the logarithm undefined. Even a convention requiring one ball would give rate zero for the two-sided fair binary shift with product measure, an ergodic homeomorphism on a compact space whose coordinate partition has $2^n$ equiprobable $n$-names and hence entropy $\log 2$. Here is a proof for the valid range.

Fix $0<\delta<1$. Compactness for $d_n$ follows from continuity of the finite orbit map into $X^n$, so $1\le r_n<\infty$. Both limiting rates are nondecreasing as the radius decreases. Write $\xi^n=\bigvee_{i=0}^{n-1}T^{-i}\xi$. The Shannon–McMillan–Breiman theorem in §4.5 applies since $m$ is invariant and ergodic.

For the upper bound choose a finite partition $\xi$ of diameter below $\varepsilon$ by disjointifying a finite cover by open $\varepsilon/3$-balls. Each nonempty join atom has $d_n$-diameter below $\varepsilon$ by the definition of the join. By Shannon–McMillan–Breiman, for any $a>0$ the atoms of $\xi^n$ with mass at least $e^{-n(h_m(T,\xi)+a)}$ together eventually have mass greater than $1-\delta$. There are at most $e^{n(h_m(T,\xi)+a)}$ such atoms and one orbit ball covers each. Thus the limsup is at most $h_m(T)+a$.

For the lower bound fix a finite partition $\xi=\{C_1,\ldots,C_k\}$ with $k\geq2$, and choose $0<b<1/2$. Fix $a>0$. By inner regularity take compact cores $K_i\subset C_i$ whose omitted union has measure less than $b/4$. Choose $2\varepsilon$ smaller than the minimum distance between distinct nonempty cores. This is possible by compactness and disjointness, and the restriction is vacuous for a single nonempty core. By the ergodic theorem, the set of points visiting the omitted remainder fewer than $bn/2$ times has measure tending to one. Intersect it with the set of points whose $n$-name atoms have mass at most $e^{-n(h_m(T,\xi)-a)}$. Shannon–McMillan–Breiman shows that the intersection $G_n$ also has measure tending to one.

Two points of $G_n$ in the same radius-$\varepsilon$ orbit ball have different names at fewer than $bn$ positions, since whenever both are in cores they occupy the same core. Consequently one such ball meets at most $\sum_{j\leq bn}\binom nj(k-1)^j$ names from $G_n$. The exponential rate of this sum is at most $H_2(b)+b\log(k-1)$, where $H_2(b)=-b\log b-(1-b)\log(1-b)$, since $b^j(1-b)^{n-j}\ge e^{-nH_2(b)}$ for $j\le bn$ and the binomial probabilities sum to one. A family covering mass $1-\delta$ covers at least $(1-\delta)/2$ of $G_n$ for large $n$. Thus, with $N_n$ denoting the name count bound above,

$$\frac{1-\delta}{2}\le r_n(\varepsilon,\delta,m)N_n e^{-n(h_m(T,\xi)-a)}.$$

Taking normalized logarithms gives

$$\liminf_n n^{-1}\log r_n(\varepsilon,\delta,m)\geq h_m(T,\xi)-a-H_2(b)-b\log(k-1).$$

This holds at every smaller scale as well. Let the scale decrease to zero, then $a,b\downarrow0$, and take the supremum over finite partitions. The one-atom partition contributes zero, already a lower bound. Combining with the upper bound gives both limits, also when entropy is infinite.
