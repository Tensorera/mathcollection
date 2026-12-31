# Chapter 11 · U.

**Label:** U.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L202-L212)

**Status:** Solved

(i) Compactness makes $\sigma_K$ finite. The pointwise triangle inequality and homogeneity give the pseudonorm axioms after taking suprema. Singletons distinguish nonzero functions, and $\sigma_{K\cup L}=\max(\sigma_K,\sigma_L)$ gives saturation. Moreover $\sigma_K\le\sigma_L$ exactly when $K\subset L$. If some $x\in K\setminus L$, a continuous compactly supported cutoff in $X\setminus L$ equal to one at $x$ contradicts domination.

A countable cofinal family of these pseudonorms therefore supplies a countable compact cover by applying domination to singletons. Conversely, given a compact cover $C_n$, choose relatively compact open $V_n\supset C_n$ and put $K_n=\bigcup_{j\le n}\overline{V_j}$. Every compact $K$ is covered by finitely many $V_j$ and hence lies in some $K_n$. This gives countable determination. By the basic neighborhoods for the family, a net converges precisely when $\sigma_K(f_\lambda-f)\to0$ for every compact $K$, which is uniform convergence on each such set.

In the sigma-compact case define $Q(f)=\sum_{n\ge1}2^{-n}\sigma_{K_n}(f)/(1+\sigma_{K_n}(f))$. The function $t/(1+t)$ is increasing, subadditive and bounded by one. Thus $Q$ is finite, subadditive and contractive for scalars of modulus at most one. Separation gives definiteness. For scalar convergence to zero, bound the tail by its geometric weight sum and use continuity on the finite initial terms. The same tail argument gives continuity at zero for the compact-convergence topology, and each individual weighted term is bounded by $Q$, giving the converse topology by cofinality.

If a norm induced this topology, its open unit ball would contain $\{f:\sigma_K(f)<r\}$ for a compact $K$ and $r>0$ by saturation. If $X$ is noncompact there is $x\notin K$ and a nonzero continuous cutoff supported in $X\setminus K$. Every scalar multiple of it would belong to the unit ball, contradicting homogeneity. For compact $X$ the sup norm works. On an empty carrier the function space is trivial and the assertions about neighborhoods are read with the trivial topology.

(ii) Suppose a net of analytic functions tends to $f$ uniformly on each compact subset of the domain. For any closed triangle contained in the domain, uniform convergence on its boundary permits passage to the limit in the contour integral since the error is bounded by perimeter times the uniform error. Each contour integral is zero by Cauchy's theorem. Thus $f$, which belongs to $C(\Delta)$, has zero integral on every such triangle and is analytic by Morera's theorem. Therefore the analytic functions form a closed linear manifold.
