# Chapter 3 · Example Q.

**Label:** Example Q.

[Indexed sums and embedded verification](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L478-L498)

**Status:** Solved

Write $s_F=\sum_{n\in F}a_n$ for finite subsets of the index set, ordered by inclusion. The following argument applies both to complex numbers and to the extended real sequences allowed in the source, where the restriction on infinities ensures every finite sum is defined.

Suppose $s_F\to s$. For a permutation $\pi$ the sets $F_k=\{\pi(1),\ldots,\pi(k)\}$ eventually contain any given finite set. Thus the corresponding partial sums $s_{F_k}$ converge to $s$ for every permutation, including the original ordering.

Conversely assume all permutations have partial sums converging to $s$. Failure of convergence of the finite-sum net gives a neighborhood $U$ of $s$ such that every finite $D$ lies in some finite $F\supseteq D$ with $s_F\notin U$. Start with $F_0=\varnothing$. At step $k$ choose such an $F_k$ containing $F_{k-1}$ and the least index not yet used. List the members of $F_k\setminus F_{k-1}$ in any order. The concatenation is a permutation because every unused least index is eventually included, and no index is repeated. The partial sums at the ends of all these nonempty blocks lie outside $U$, a contradiction. The same construction starts at zero for $\mathbb N_0$, and neighborhoods of either infinity work exactly as finite-limit neighborhoods do.

For complex scalars this also gives the absolute convergence criterion directly. Absolute convergence bounds the modulus of every omitted finite tail by the corresponding absolute tail. Conversely a convergent finite-sum net is bounded on all finite sets, since adjoining a fixed threshold set changes any sum by one of finitely many subsums of that set. Restricting to finite sets where the real part is nonnegative or negative bounds both positive and negative real-part totals. The same holds for the imaginary part. Since $|z|\le|\Re z|+|\Im z|$, the absolute series converges.
