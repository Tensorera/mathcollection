# 16.8.3(1)

**Label:** 16.8.3(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s08-direct-sum-decompositions-and-idempotent-multipliers.tex#L58)

Set $S_i=\{n:e_n\in V_i\}$. Translation invariance and Fejér approximation show that $V_i$ is exactly the set of functions with Fourier support in $S_i$. The disjointness and covering arguments give a partition of $\mathbb Z$ by these sets, allowing empty parts. Taking Fourier coefficients in the stipulated expansion of $f$ yields $\widehat f_i=1_{S_i}\widehat f$.

Consequently $P_if=f_i$ is a linear projection onto $V_i$. Its graph is closed because convergence of input and output implies coefficientwise convergence and preserves this formula. Thus $P_i$ is bounded. The sequence $1_{S_i}$ defines an idempotent pseudomeasure $\sigma_i$, and $P_if=\sigma_i*f$ by uniqueness. Its fixed points are exactly the functions whose coefficients vanish off $S_i$. The projections are pairwise orthogonal. Their grouped sums converge strongly to the identity by hypothesis, so they are uniformly bounded and their symbols converge boundedly to one. These give all the requirements of an idempotent decomposition.
