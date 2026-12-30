# GTM176 · Problem 6-12

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

**(a)** Let $\gamma:(a,b)\to M$ be a maximal unit-speed geodesic and suppose $b\lt \infty$. Take $t_0\in(a,b)$ with $b-t_0\lt \delta/2$. The maximal geodesic starting at $\gamma(t_0)$ with velocity $\gamma'(t_0)$ is defined on $(-\delta,\delta)$, so $\gamma$ extends to $t_0+\delta/2\gt b$, a contradiction. Similarly $a=-\infty$. So $M$ is geodesically complete, hence complete.

**(b)** If $0\lt \delta\lt \mathop{\mathrm{inj}}(M)$, then for every $p$ the exponential map is defined on the ball of radius $\delta$ in $T_pM$, so all unit-speed geodesics starting at $p$ are defined on $(-\delta,\delta)$. Apply (a).

**(c)** Isometries preserve injectivity radii, so $\mathop{\mathrm{inj}}(p)$ is the same positive number (or $\infty$) for all $p$. Apply (b).

**(d)** Let $M=\mathbb R\times\mathbb S^1$ with the metric $g=dt^2+e^{-2t}d\theta^2$. *Complete:* a curve joining points with $t=t_1$, $t=t_2$ has length at least $|t_1-t_2|$; so a bounded set is contained in $[-T,T]\times\mathbb S^1$, which is compact. So closed bounded sets are compact, and $M$ is complete. *Zero injectivity radius:* let $p=(t_0,\theta_0)$. The circle $t=t_0$ is a loop at $p$ of length $l=2\pi e^{-t_0}$, not null-homotopic in $M$. If $\mathop{\mathrm{inj}}(p)\gt l/2$, there would be a geodesic ball around $p$ of radius $\gt l/2$; it contains the loop, whose points have distance at most $l/2$ from $p$, and it is contractible, so the loop would be null-homotopic. So $\mathop{\mathrm{inj}}(p)\le\pi e^{-t_0}$, and the infimum over $p$ is $0$. $\blacksquare$
