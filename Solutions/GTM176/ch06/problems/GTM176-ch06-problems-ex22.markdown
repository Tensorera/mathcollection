# GTM176 · Problem 6-22

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** the "if" part is false as stated; only "complete $\Rightarrow$ condition" is true. Counterexample: the closed strip between two logarithmic spirals converging to a removed point
- **Check:** we prove the true implication and give the counterexample

**Complete $\Rightarrow$ condition.** Let $(M,d_g)$ be complete and let $\gamma:[0,b)\to M$, $b\lt \infty$, be a geodesic that cannot be extended to a geodesic on a larger interval $[0,b')$. $\gamma$ has constant speed $c$ (constant geodesics are extendible, so $c\gt 0$), and $d_g(\gamma(s),\gamma(t))\le c|s-t|$. So as $t\nearrow b$, $\gamma(t)$ is Cauchy and converges to some $q\in M$. If $q$ were an interior point of $M$, then as in Problem 6-10, by a uniformly normal neighborhood of $q$ in $\mathop{\mathrm{Int}}M$, $\gamma$ could be extended beyond $b$. So $q\in\partial M$.

**Condition $\not\Rightarrow$ complete.** Let

```math
M=\{\rho e^{i\theta}\in\mathbb C:\ \theta\in\mathbb R,\ e^{-\theta}\le\rho\le2e^{-\theta}\}.
```

Since $2\lt e^{2\pi}$, the turns of this spiral strip are disjoint, and $(\rho,\theta)$ are coordinates on $M$. $M$ is a connected 2-manifold with boundary, embedded in $\mathbb C\setminus\lbrace 0\rbrace$, whose boundary consists of the two spirals $\rho=e^{-\theta}$, $\rho=2e^{-\theta}$. $M$ is closed in $\mathbb C\setminus\lbrace 0\rbrace$ (near a point $z\neq0$ only finitely many turns pass). Give $M$ the Euclidean metric.

*$M$ is not complete.* The curve $\sigma(\theta)=\frac32e^{-\theta+i\theta}$, $\theta\ge0$, lies in $M$ and has finite length $\int_0^\infty\frac32\sqrt2e^{-\theta}d\theta$. So $\sigma(k)$, $k=1,2,\dots$, is a Cauchy sequence for $d_g$. It converges to $0\notin M$ in $\mathbb C$, so it has no limit in $M$ (convergence for $d_g$ implies convergence in $\mathbb C$, as $d_g\ge$ Euclidean distance).

*The condition holds.* Geodesics of $M$ are Euclidean line segments contained in $M$. Let $\gamma:[0,b)\to M$ be a geodesic, $b\lt \infty$, that cannot be extended. $\gamma(t)=z_0+tw$ converges in $\mathbb C$ to $z=z_0+bw$. $z\neq0$: otherwise $\gamma$ would be contained in a ray from $0$, $\arg\gamma$ constant and $\rho\to0$ continuously; but a ray meets $M$ in the disjoint intervals $e^{-\theta_0-2\pi k}\le\rho\le2e^{-\theta_0-2\pi k}$, so it leaves $M$. As $M$ is closed in $\mathbb C\setminus\lbrace 0\rbrace$, $z\in M$. If $z$ were an interior point of $M$, $\gamma$ could be extended as a straight segment. So $z\in\partial M$, and $\gamma(t)\to z$ in $M$. (If also $b=\infty$ is admitted: a half-line is not contained in $M$, since it is unbounded with $\arg$ converging.)

So the condition does not imply completeness. $\blacksquare$
