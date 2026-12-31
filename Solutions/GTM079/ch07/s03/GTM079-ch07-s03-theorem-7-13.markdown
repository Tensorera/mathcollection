# Theorem 7.13

**Label:** Theorem 7.13

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L56-L82)

(i) Interpret the indicated two-sided product as indexed by all integers, and the word of length $n$ as prescribing coordinates $0$ through $n-1$. The last coordinate printed as $n+1$ in line 62 conflicts with the $n$-tuple and the subsequent proof. For a nonempty closed invariant subshift $X_1$, the restrictions of the coordinate-zero cylinders form a clopen generator for $T|_{X_1}$. The nonempty members of its $n$-time join are pairwise disjoint and correspond bijectively to the $\theta_n(X_1)$ occurring words. Thus the minimum subcover has exactly this size. Theorems 7.1 and 7.11 give $h(T|_{X_1})=\lim_n n^{-1}\log\theta_n(X_1)$.

(ii) In an irreducible finite directed graph every admissible finite path extends to a bi-infinite path, since one can continue at either end by repeating a cycle through its endpoint. Consequently $\theta_n(X_A)=\sum_{i,j}(A^{n-1})_{ij}$. By Perron–Frobenius choose a strictly positive vector $v$ with $Av=\lambda v$. Put $a=\min_i v_i>0$ and $b=\max_i v_i$. Then $a\sum_j(A^{n-1})_{ij}\le\lambda^{n-1}v_i\le b\sum_j(A^{n-1})_{ij}$. Summing over $i$ bounds $\theta_n$ above and below by positive constants times $\lambda^{n-1}$. The normalized logarithms tend to $\log\lambda$. This argument also covers irreducible matrices of period greater than one.
