# §7.3 — Closedness and invariance of X_β

**Label:** §7.3 — Closedness and invariance of X_β

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L90-L92)

Let $X=\{0,\ldots,k-1\}^{\mathbb N}$ and let $a$ be the greedy expansion of one. The set $\{x:x>a\}$ is open, since its membership is witnessed by a first differing coordinate and hence by a finite initial cylinder. Thus $C=\{x:x\le a\}$ is closed and $X_\beta=\bigcap_{n\ge0}T^{-n}C$ is closed. It is compact as a closed subset of the compact product and nonempty because the zero sequence belongs to it.

Reindexing the defining conditions gives $TX_\beta\subset X_\beta$. Conversely, for $x\in X_\beta$, put $y=(0,x_1,x_2,\ldots)$. Since $a_1=\lfloor\beta\rfloor\ge1$, $y<a$. Every positive shift of $y$ is a nonnegative shift of $x$, hence also at most $a$. Thus $y\in X_\beta$ and $Ty=x$. This gives $TX_\beta=X_\beta$ and justifies use of the one-sided word-count formula.
