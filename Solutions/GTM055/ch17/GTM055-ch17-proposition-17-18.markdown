# Chapter 17 · Proposition 17.18.

**Label:** Proposition 17.18.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L964-L976)

**Status:** Solved

Let $V=L(b)$ and $\omega(\delta)=\sup_{|s-t|\le\delta}\|\Phi(s)-\Phi(t)\|$. Uniform continuity gives $\omega(\delta)\to0$. If a partition of mesh at most $\delta$ is refined, telescope the old increment on each interval into its new increments. The difference of the two tagged sums is bounded by $\omega(\delta)$ times the sum of the moduli of the new increments, hence by $V\omega(\delta)$. Two arbitrary fine partitions admit a common refinement with common tags there. Their sums thus differ by at most $2V\omega(\delta)$. Completeness supplies the integral by the Cauchy criterion.

Variation is additive on adjacent intervals, by inserting their common endpoint into partitions and concatenating partitions approaching the individual suprema. Therefore $|\alpha(t_i)-\alpha(t_{i-1})|\le L(t_i)-L(t_{i-1})$. Every tagged vector sum satisfies

$$\|s\|\le\sum_i\|\Phi(\tau_i)\|[L(t_i)-L(t_{i-1})]\le\max_{[a,b]}\|\Phi\|\,L(b).$$

The middle sums converge by the preceding existence argument applied to the continuous scalar function $\|\Phi\|$ and the increasing integrator $L$. Passing to the limit gives both asserted inequalities.
