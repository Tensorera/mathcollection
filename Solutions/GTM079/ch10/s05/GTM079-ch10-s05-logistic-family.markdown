# §10.5 Transformations of intervals and the family Tₐ

**Label:** §10.5 Transformations of intervals and the family Tₐ

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s05-transformations-of-intervals.tex#L4)

The source poses the general problem of finding absolutely continuous invariant measures and their ergodic properties for $T_a(x)=ax(1-x)\bmod1$, $a>0$. Here are explicit regimes and the invariant-density equation.

For $0<a\leq1$, reduction modulo one is unnecessary and $0\leq T_a(x)<x$ for $0<x<1$. Every forward orbit tends to zero, since its limit is a fixed point and there is no positive fixed point in this range. If $\mu$ is an invariant probability, dominated convergence applied to $x\mapsto x$ gives $\int x\,d\mu=\lim_n\int T_a^n(x)\,d\mu=0$. Thus $\mu=\delta_0$ and there is no absolutely continuous invariant probability.

For $1<a\leq2$, after one iteration points lie in $[0,a/4]\subset[0,1/2]$, where the map is increasing. The positive fixed point $b=1-1/a$ lies in this interval. For $0<x<b$ one has $x<T_a(x)\leq b$, and for $b<x\leq a/4$ one has $b\leq T_a(x)<x$. Every positive orbit therefore tends to $b$. Invariant probabilities are mixtures of $\delta_0$ and $\delta_b$ by dominated convergence on continuous test functions, again excluding absolutely continuous invariant probabilities.

For $2<a\le3$, write $f=T_a$, $M=a/4$ and $L=f(M)=a^2(4-a)/16$. Then $L>1/2$ since $a^2(4-a)-8=(a-2)(-a^2+2a+4)>0$. Also $1/2<b<M$ and $L<b$ by strict decrease on $[1/2,M]$. Every positive orbit enters $[1/2,M]$, since otherwise after one step it would increase to a positive fixed point at most $1/2$. This interval maps into itself and $f^2$ is increasing there. Its iterates from any point are monotone (compare the first two terms) and converge to a fixed point of $f^2$. But

$$f^2(x)-x=-a x(x-b)\big(a^2x^2-a(a+1)x+a+1\big).$$

The quadratic has discriminant $a^2(a+1)(a-3)$ and at $a=3$ its double root is $b$. Thus both parity subsequences converge to $b$, giving the same invariant probabilities as before.

At $a=4$, put $H(t)=\sin^2(\pi t)$ and let $D(t)=2t\bmod1$ on the circle. The double-angle formula gives $4H(t)(1-H(t))=H(Dt)$. The reduction modulo one changes the value at the critical point where the unreduced expression is one. The semiconjugacy holds outside a finite null set, sufficient for the probability calculation. The pushforward of Lebesgue probability by $H$ has density $\rho(x)=1/(\pi\sqrt{x(1-x)})$ on $(0,1)$, obtained by adding the inverse derivative contributions of the two branches. It is invariant under $T_4$. Doubling is mixing, as seen first on binary cylinders by independence of disjoint coordinate blocks and then by approximation on Borel sets. Its factor is mixing and hence ergodic. Since this density is positive almost everywhere, any other absolutely continuous invariant probability is absolutely continuous with respect to this ergodic probability and must equal it, for example by applying Birkhoff averages of continuous functions and integrating against the other probability.

In general split the map into its finitely many monotone branches away from the critical point and the reduction discontinuities. Change of variables gives the necessary and sufficient density equation

$$\rho(y)=\sum_{x:\,ax(1-x)\equiv y\pmod1}\frac{\rho(x)}{a|1-2x|}$$

for almost every $y$, with $\rho\geq0$ and $\int_0^1\rho=1$. The exceptional critical values may be omitted. This characterizes the problem as an invariant-density equation but does not classify all remaining parameters or their ergodic properties. The references to billiards, the Lorenz equation and complex dynamics describe motivations and supply no specific reduction data.

**Further explicit parameters.** For every $a=4k$ with $k$ a positive integer there is a unique absolutely continuous invariant probability, equivalent to length and exact (hence mixing). To see this use $x=h(t)=\sin^2(\pi t/2)$ on $[0,1]$, a homeomorphism preserving the null class in both directions by local smoothness on the interior. Ignore branch endpoints and their countably many preimages. For $u=k\sin^2(\pi t)$ the map $F=h^{-1}T_a h$ has $2k$ full branches, one on each monotone passage from integer to adjacent integer. With $y=u-j$, $j<u<j+1$,

$$|F'(t)|^2=\frac{4u(k-u)}{y(1-y)}\ge4.$$

Here the inverse branches on the increasing half are
$g_j(s)=\pi^{-1}\arcsin\sqrt{(j+h(s))/k}$, $0\le j<k$, and the others are $1-g_j$. They extend smoothly one-sidedly to the endpoints (at zero use $\sqrt{h(s)}=\sin(\pi s/2)$ and at one use the complementary cosine). Their derivatives may vanish at endpoints, so uniform logarithmic distortion on the closed interval cannot be assumed.

Indeed the transfer operator $P$ of $F$ is $Pv=\sum_g |g'|v\circ g$. It preserves integrals and contracts $L^1$ by substitution. For absolutely continuous $v$, differentiation and substitution give
$$\|(Pv)'\|_1\le\tfrac12\|v'\|_1+\int w|v|,$$
where $w(g(s))=|g''(s)|/|g'(s)|$ in each branch interior. This weight is integrable since its integral is $\sum_g\int |g''|$. Choose $C$ with $\int_{w>C}w<1/4$. Using $\|v\|_\infty\le\|v\|_1+\|v'\|_1$ gives a bound $\tfrac34\|v'\|_1+(C+1/4)\|v\|_1$. Consequently the Cesàro averages of $P^n1$ have uniformly bounded variation. By compactness of bounded sets of $BV$ in $L^1$ a subsequence converges to a probability density $r$ of bounded variation, fixed by $P$ by telescoping.

For clarity, exactness follows directly from the same estimate. Every probability density $v$ of bounded variation satisfies
$$\operatorname{Var}(P^n v)\le(3/4)^n\operatorname{Var}(v)+4C+1$$
by approximation with smooth densities of converging variation (extend by endpoint traces and mollify, then normalize) and lower semicontinuity. Any such density is bounded below by a positive constant on some open interval, using a continuity point of its bounded variation representative with positive value. This interval contains an entire inverse branch interval of some iterate, since level-$n$ intervals have lengths at most $2^{-n}$. Thus some iterate of the density is positive almost everywhere, since the inverse derivative is positive in the interior. In particular $r>0$ almost everywhere.

For two bounded variation probability densities the distance between their iterates decreases to a limit. By compactness take a simultaneous subsequential limit of the iterates. Its two components are bounded variation densities and their distance stays at that limit under every further iterate by continuity. If different, the positive and negative parts of their difference have equal positive integrals and bounded variation. After normalization both become positive almost everywhere after sufficiently many steps (positivity persists by the branch formula). Their overlap strictly decreases the norm of the difference, a contradiction. Hence $P^nv\to r$ in $L^1$ for every probability density by approximation and contraction. This proves uniqueness. For a tail event $A=F^{-n}B_n$ modulo $r\,dt$ for every $n$, of positive probability $p$, apply convergence to $v=r1_A/p$. Its $n$th image gives $B_n$ mass one while $r$ gives it mass $p$, forcing $p=1$. This proves exactness, and testing the same convergence against a fixed indicator gives mixing. Transport by $h$ proves the assertions for $T_a$.

**An existence criterion for arbitrary parameters.** Write $m$ for length and $v_N$ for the average of the first $N$ iterates of the constant density one under the branch operator in the displayed density equation, starting with iterate zero. An absolutely continuous invariant probability exists exactly when
$$\limsup_{N\to\infty}\int\min(v_N,1)\,dm>0.$$
Indeed, if $\rho$ is invariant, choose $K\ge1$ so that $\int\min(\rho,K)>1/2$. The corresponding averages starting at this truncation have the same integral and are bounded by both $\rho$ and $Kv_N$. On $\{\rho\le D\}$ for sufficiently large $D\ge1$ they therefore have integral at least $1/4$, and are bounded there by $\max(K,D)\min(v_N,1)$.

Conversely regard the interval as a circle identifying its endpoints. The map is continuous there, even at the reduction cuts. Along a subsequence with overlap bounded away from zero, take simultaneous weak limits of $v_N m$ and $\min(v_N,1)m$ by compactness. The former limit is invariant by telescoping and continuity, and dominates the latter, a nonzero measure dominated by length (test against continuous nonnegative functions). Its absolutely continuous part is therefore nonzero. Pushforward preserves absolute continuity by the branch formula and preserves singularity because the map is piecewise Lipschitz and sends null sets to null sets. Uniqueness of Lebesgue decomposition makes the absolutely continuous part invariant, so it can be normalized.

The criterion uses only $a$ and length but does not evaluate the limit or determine the ergodic behavior throughout $a>3$ outside the multiples of four. The probability convention matters here. Nonzero finite measures normalize, the zero measure would work trivially for every parameter, and the argument does not classify infinite invariant densities.
