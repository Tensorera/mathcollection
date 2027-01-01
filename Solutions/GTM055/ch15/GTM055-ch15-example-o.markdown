# Chapter 15 · Example O.

**Label:** Example O.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L652-L684)

**Status:** Solved

For a locally integrable $f$ and $\varphi\in\mathcal D_K(U)$ the product is integrable and $|T_f(\varphi)|\leq\sigma_{K,0}(\varphi)\int_K|f|\,d\mu_n$. Thus $T_f$ is an order-zero distribution by Example N. Linearity in both entries follows from the integral, and equality almost everywhere gives equal distributions.

Conversely suppose $T_f=0$. For a nondegenerate closed cell $Z\subset U$ choose the bump $0\leq\psi\leq1$ positive in the interior, supported on $Z$, with each $\psi^{1/m}$ smooth as in Problem 11V. These test functions tend pointwise to the indicator of the interior. Dominated convergence with dominating function $|f|\chi_Z$ and the null boundary of $Z$ give $\int_Z f\,d\mu_n=\lim_m T_f(\psi^{1/m})=0$.

On each relatively compact open $V$ with closure in $U$, the complex measure $\nu(A)=\int_A f\,d\mu_n$ is finite. It vanishes on closed cells in $V$, and hence on their finite unions by inclusion-exclusion, with degenerate intersections null. Every open subset of $V$ is a countable union of such cells, obtained from rational boxes with closures inside it. Continuity under increasing unions gives zero on all these open sets, and uniqueness of finite measures, applied to real and imaginary parts, gives zero on all Borel sets. Testing the sets where the real or imaginary part exceeds $1/m$ or is below $-1/m$ proves $f=0$ almost everywhere on $V$. A countable exhaustion yields the assertion on $U$. Applying it to $f-g$ proves injectivity after identifying functions equal almost everywhere.
