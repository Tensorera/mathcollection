# Theorem 6.4

**Label:** Theorem 6.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s01-measures-on-metric-spaces.tex#L78-L102)

If $X$ is empty there are no probability measures, so the empty metric suffices. Otherwise $C(X)$ has no isolated points (add arbitrarily small nonzero constants), so deleting zero from a dense family preserves density.

The formula in line 81 requires $f_n\ne0$ for every $n$. A dense sequence may contain the zero function, in which case the printed expression contains $0/0$. Delete zero terms and reindex, or choose a countable dense family of nonzero functions from the outset. Such a family exists by separability of $C(X)$ for compact metric $X$.

Write $I_f(m)=\int f\,dm$ and set $D(m,\mu)=\sum_{n\ge1}2^{-n}|I_{f_n}(m)-I_{f_n}(\mu)|/\|f_n\|_\infty$. Each summand is at most $2^{1-n}$, so the series converges uniformly. Symmetry, nonnegativity and the triangle inequality follow termwise. If $D(m,\mu)=0$, the two integration functionals agree on the dense family. For any $f\in C(X)$ their difference at $f$ is bounded by $2\|f-f_n\|_\infty$ for every $n$, and hence vanishes. Theorem 6.2 gives $m=\mu$.

Every $I_{f_n}$ is continuous for $D$ because its oscillation between $m,\mu$ is at most $2^n\|f_n\|_\infty D(m,\mu)$. Every $I_f$ is a uniform limit of such evaluations, by the estimate $|I_f(m)-I_g(m)|\le\|f-g\|_\infty$. Thus the weak* topology is contained in the metric topology. Conversely, for fixed $\mu$ each finite partial sum defining $D(m,\mu)$ is weak* continuous, and uniform convergence makes its limit continuous. Every metric ball is weak* open. This proves metrizability and the corrected formula. The literal unrestricted dense-family formula is undefined when a zero term occurs.
