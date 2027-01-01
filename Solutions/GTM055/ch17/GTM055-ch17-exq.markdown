# Chapter 17 · Q.

**Label:** Q.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L219)

**Status:** Solved

For a complex measure $\zeta$, interpret the vector integral using $d\zeta=h\,d|\zeta|$ as $\int h\Phi\,d|\zeta|$. Its norm is at most $\int\|\Phi\|\,d|\zeta|$. This exists for the bounded continuous mapping in the question because $|\zeta_\alpha|$ is finite.

Suppose first that $\alpha$ is right-continuous on the interior. For a partition $a=t_0<\cdots<t_N=b$ and tags $\tau_i$, define the step mapping $S$ to be $\Phi(\tau_1)$ on $[a,t_1]$ and $\Phi(\tau_i)$ on $(t_{i-1},t_i]$ for $i>1$. Example 8K gives the measures of these pieces as $\alpha(t_i)-\alpha(t_{i-1})$. Thus $\int S\,d\zeta_\alpha$ equals the tagged sum. Uniform continuity gives $\|S-\Phi\|_\infty\to0$ with the mesh, and the finite variation bound gives convergence of these integrals to $\int\Phi\,d\zeta_\alpha$.

For general bounded variation, replace $\alpha(t)$ by $\alpha(t+)$ at interior points while retaining the endpoint values. Call the resulting function $\beta$. Example 8K gives $\zeta_\beta=\zeta_\alpha$. The difference $d=\alpha-\beta$ vanishes at the endpoints and satisfies $\sum_{a<t<b}|d(t)|\le\operatorname{Var}\alpha$, since for any finite collection of distinct points one can choose disjoint short right intervals and take limits of their increments. Discrete summation by parts gives $\sum_i\Delta d_i\Phi(\tau_i)=\sum_{i=1}^{N-1}d(t_i)[\Phi(\tau_i)-\Phi(\tau_{i+1})]$. Its norm is bounded by $\operatorname{Var}(\alpha)\omega_\Phi(2\operatorname{mesh}\mathcal P)$, tending to zero. Therefore both integrators yield the same Riemann–Stieltjes integral, proving the equality. For $a=b$ both integrals are zero with the degenerate-interval convention.
