# 15.2.5 (verification of the inductive construction)

**Label:** 15.2.5 (verification of the inductive construction)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s02-construction-and-examples-of-sidon-sets.tex#L196-L211)

At each step $S_k$ is finite because there are finitely many selections of indices and coefficients. It includes each $\pm n_j$ already selected, so the next nonzero choice exists in the infinite $A$ and has a new absolute value. Thus the resulting $E$ is infinite and asymmetric.

Suppose $n=\sum_{j\in J}\epsilon_jn_j$ with distinct indices, $|J|>1$, and $n=0$ or $n=n_r$. Move $n$ to the right and combine like indices. There remains a nonzero relation. Its coefficients are $\pm1$ except possibly one $\pm2$, arising when $r\in J$ with negative sign. If the coefficient of $n_r$ cancels, some other coefficient remains since $|J|>1$. Let $l$ be the largest index with nonzero coefficient. Solving for $n_l$ expresses it as a combination of earlier terms with coefficients $\pm1,\pm2$ and at most one double coefficient, or with all coefficients $\pm1/2$ if its own coefficient was double. In either case $n_l\in S_{l-1}$, contrary to construction. A relation with just one surviving term would contradict $n_l\ne0$.

In particular there are no nonempty asymmetric zero-sum subsets of $E\cup(-E)$. To justify the final Sidon inference explicitly, for finite $H\subset E$ expand $P_H=\prod_{n\in H}(1+\tfrac12 e^{inx}+\tfrac12e^{-inx})$. Positivity and absence of zero relations give $\widehat P_H(0)=1$. The nonnegative coefficient at any frequency is at most one, hence there are at most $2^s$ signed representations of size $s$ using $H$. Exhaustion gives the Rider property and 15.2.3 applies.
