# Chapter III, §4, matrix of A relative to (f₁, …, fₖq)

**Label:** Chapter III, §4, matrix of A relative to (f₁, …, fₖq)

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch02-cyclic-subspaces.tex#L175)

**Status:** Solved

Write $\pi(t)=t^q-\sum_{j=0}^{q-1}\rho_jt^j$ and $f_{rq+j+1}=e\pi(A)^{k-1-r}A^j$ for $0\le r<k$ and $0\le j<q$. Within each group of $q$ vectors the first $q-1$ are carried to their successors. For the final vector of a group, use $A^q=\pi(A)+\sum_j\rho_jA^j$. This gives

```math
 f_{(r+1)q}A=\sum_{j=0}^{q-1}\rho_j f_{rq+j+1}
 +\begin{cases}0&r=0,\\f_{(r-1)q+1}&r>0.\end{cases}
```

The first case uses $e\pi(A)^k=0$. In the book's row convention the diagonal blocks are therefore the companion matrix $P$ with superdiagonal ones and final row $(\rho_0,\ldots,\rho_{q-1})$. Immediately below the block diagonal are copies of $N=E_{q1}$, and all remaining blocks vanish. This also covers $q=1$.
