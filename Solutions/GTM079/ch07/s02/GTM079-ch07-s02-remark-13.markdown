# §7.2 Remarks (13)

**Label:** §7.2 Remarks (13)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-remarks.tex#L55-L59)

For the metric space $(K,d_n)$, a spanning set in the sense of metric covering theory is a subset of $K$ whose closed radius-$\varepsilon$ balls cover $K$. Its minimum cardinality is $r'_n(\varepsilon,K)$. A separated subset of that metric space has pairwise distances greater than $\varepsilon$, so its maximum cardinality is $s_n(\varepsilon,K)$.

By the definitions at the start of line 55, the corresponding $\varepsilon$-entropy and $\varepsilon$-capacity are therefore $\log r'_n(\varepsilon,K)$ and $\log s_n(\varepsilon,K)$ respectively. The subsequent prose identifies them with the cardinalities themselves and omits both logarithms. That literal identification is false, for example on a singleton where each cardinality is one and each logarithm is zero.

More explicitly, take $n\ge1$, $\varepsilon>0$ and nonempty compact $K$. The conditions are $\forall x\in K\ \exists y\in F:\ d_n(x,y)\le\varepsilon$ and $\forall y,z\in E$ with $y\ne z$, $d_n(y,z)>\varepsilon$. Compactness persists for $d_n$ by continuity of the finite orbit map into the product with maximum metric. A finite cover by open balls of radius $\varepsilon/2$ bounds separated cardinalities, so a largest separated set exists. It spans, since otherwise one could add an uncovered point. Even with centers outside $K$, each closed ball of radius $\varepsilon/2$ contains at most one such point. Hence
$$
r_n(\varepsilon,K)\le r'_n(\varepsilon,K)\le s_n(\varepsilon,K)\le r_n(\varepsilon/2,K).
$$
Apply $n^{-1}\log$, then $\limsup_{n\to\infty}$. Both outer rates tend to $h(T;K)$ as $\varepsilon\downarrow0$ by monotonicity and definition, even for infinite entropy. For empty $K$ the counts vanish and the logarithms require a convention.

With the logarithms included, Remarks (9) and (10) yield exactly the displayed formulas for $h(T;K)$ as the resolution limit of the upper asymptotic rate of either metric quantity. The quantifiers in the spanning and separation definitions must also use the same center variable and the same separated set throughout.
