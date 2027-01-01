# Theorem 8.3

**Label:** Theorem 8.3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s01-the-entropy-map.tex#L136-L150)

Let $\xi_n$ be the finite Borel partitions with diameters tending to zero, as in the partition convention of this section. Fix a finite Borel partition $\eta=\{A_1,\ldots,A_r\}$ and a small $e>0$. By regularity choose compact sets $K_i\subset A_i$ with $\mu(X\setminus\bigcup_iK_i)<e$. The nonempty $K_i$ are pairwise disjoint compact sets. If at least two are nonempty their pairwise distances have a positive minimum $b$. If at most one is nonempty take any $b>0$.

For all sufficiently large $n$, $\operatorname{diam}\xi_n<b$. Each $\xi_n$-atom then meets at most one $K_i$. Label that atom by $i$ when it meets $K_i$, and label the remaining atoms arbitrarily. The resulting prediction of the $\eta$ label from $\xi_n$ has error probability $e_n\le e$. Recording first whether the prediction errs and then, on error, the true label gives $H_\mu(\eta\mid\xi_n)\le H_2(e_n)+e_n\log r$. For $e<1/2$ this is at most $H_2(e)+e\log r$, which tends to zero with $e$.

The entropy chain rule and invariance give $h_\mu(T,\eta)\le h_\mu(T,\xi_n)+H_\mu(\eta\mid\xi_n)$ by applying the corresponding bound to the $N$-time joins and dividing by $N$. It follows that $\liminf_n h_\mu(T,\xi_n)\ge h_\mu(T,\eta)$. Taking the supremum over all finite $\eta$ gives the lower bound $h_\mu(T)$. The opposite upper bound holds for every $n$ by definition. This proves the asserted limit, whether finite or infinite, without a nesting assumption.
