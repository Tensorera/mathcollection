# §10.5 Transformations of intervals and the family Tₐ

**Label:** §10.5 Transformations of intervals and the family Tₐ

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s05-transformations-of-intervals.tex#L4)

The source poses the general problem of finding absolutely continuous invariant measures and their ergodic properties for $T_a(x)=ax(1-x)\bmod1$, $a>0$. Here are explicit regimes and the invariant-density equation.

For $0<a\leq1$, reduction modulo one is unnecessary and $0\leq T_a(x)<x$ for $0<x<1$. Every forward orbit tends to zero, since its limit is a fixed point and there is no positive fixed point in this range. If $\mu$ is an invariant probability, dominated convergence applied to $x\mapsto x$ gives $\int x\,d\mu=\lim_n\int T_a^n(x)\,d\mu=0$. Thus $\mu=\delta_0$ and there is no absolutely continuous invariant probability.

For $1<a\leq2$, after one iteration points lie in $[0,a/4]\subset[0,1/2]$, where the map is increasing. The positive fixed point $b=1-1/a$ lies in this interval. For $0<x<b$ one has $x<T_a(x)\leq b$, and for $b<x\leq a/4$ one has $b\leq T_a(x)<x$. Every positive orbit therefore tends to $b$. Invariant probabilities are mixtures of $\delta_0$ and $\delta_b$ by dominated convergence on continuous test functions, again excluding absolutely continuous invariant probabilities.

At $a=4$, put $H(t)=\sin^2(\pi t)$ and let $D(t)=2t\bmod1$ on the circle. The double-angle formula gives $4H(t)(1-H(t))=H(Dt)$. The reduction modulo one changes the value at the critical point where the unreduced expression is one. The semiconjugacy holds outside a finite null set, sufficient for the probability calculation. The pushforward of Lebesgue probability by $H$ has density $\rho(x)=1/(\pi\sqrt{x(1-x)})$ on $(0,1)$, obtained by adding the inverse derivative contributions of the two branches. It is invariant under $T_4$. Doubling is mixing, as seen first on binary cylinders by independence of disjoint coordinate blocks and then by approximation on Borel sets. Its factor is mixing and hence ergodic. Since this density is positive almost everywhere, any other absolutely continuous invariant probability is absolutely continuous with respect to this ergodic probability and must equal it, for example by applying Birkhoff averages of continuous functions and integrating against the other probability.

In general split the map into its finitely many monotone branches away from the critical point and the reduction discontinuities. Change of variables gives the necessary and sufficient density equation

$$\rho(y)=\sum_{x:\,ax(1-x)\equiv y\pmod1}\frac{\rho(x)}{a|1-2x|}$$

for almost every $y$, with $\rho\geq0$ and $\int_0^1\rho=1$. The exceptional critical values may be omitted. This characterizes the problem as an invariant-density equation but does not classify all remaining parameters or their ergodic properties. The references to billiards, the Lorenz equation and complex dynamics describe motivations and supply no specific reduction data.
