# GTM176 · Problem 6-6

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** The assertion is false when only the ball of the specified radius is tested, as printed.

**Counterexample.** On the open unit disk $M$ we perturb the Euclidean metric near $(1,0)$. The whole disk will be a convex geodesic ball about $0$, but smaller circles near its boundary will bend the wrong way along the positive horizontal ray.

Choose a smooth cutoff $0\le\chi\le1$ on $\mathbb R$ supported in $(-1,1)$ and equal to $1$ on $[-1/2,1/2]$. Put $\psi(u)=(u+u^2)\chi(u)$. For small $h>0$ use polar coordinates and set
```math
g_\lambda=dr^2+f_\lambda^2\,d\theta^2,\qquad
f_\lambda=r+\lambda h\psi((1-r)/h)\chi(\theta/h),
\qquad 0\le\lambda\le1,
```
extending the angular cutoff periodically from $(-\pi,\pi]$. These metrics are smooth on the plane, Euclidean outside the closed Euclidean disk $D$ of radius $3h$ about $(1,0)$, with $f_\lambda=r+O(h)>0$ on the perturbation region. We use $g_1$ restricted to $M$. Radial rays are unit-speed geodesics, so $\exp_0$ is the identity on the open unit tangent disk and cannot be defined on a larger ball in this manifold.

**Convexity of the whole disk.** We verify uniqueness as required before Theorem 6.17. Uniformly in $\lambda$, the Cartesian metric differs from the identity by $O(h)$, with bounded first derivatives and second derivatives $O(1/h)$ by differentiation near $(1,0)$. Hence unit-speed geodesics have Euclidean speed $1+O(h)$ and bounded Euclidean acceleration, and Gaussian curvature is $O(1/h)$. Both acceleration and curvature vanish outside $D$.

Starting at first contact with $D$ (or initially inside), the projection of velocity on its direction at that time stays above $1/2$ for $14h$ by the acceleration bound. Thus the geodesic exits within $14h$ and cannot return because it continues straight outward. Consequently for any unit-speed segment of length $L\le3$,
```math
\gamma(t)=\gamma(0)+t\dot\gamma(0)+O(h),\qquad
\int_0^L |K(\gamma(t))|\,dt\le C.
```
In particular no segment of length $3$ has both ends in the closed unit disk for sufficiently small $h$.

For segments contained in the closed unit disk, visits to $D$ occur only at times with $\min(t,L-t)=o(1)$ uniformly as $h\to0$. Otherwise a convergent subsequence of initial data, lengths and visiting times would give a straight unit-speed segment in the closed disk touching $(1,0)$ at an interior time, impossible by strict convexity. Thus for small $h$
```math
\int_0^L\min(t,L-t)|K(\gamma(t))|\,dt<1.
```
No nonzero Jacobi field can vanish at both ends. Its tangential part is affine and hence zero, and its normal coefficient $j$ in a parallel frame satisfies $j''+Kj=0$. Cauchy–Schwarz gives $j(t)^2\le\min(t,L-t)\int_0^L(j')^2$, so integration by parts in $\int(j')^2=\int Kj^2$ forces $j=0$. The exponential differential is therefore nonsingular by Proposition 10.10.

Fix such an $h$ and $p,q\in M$. Count initial vectors giving geodesics on $[0,1]$ from $p$ to $q$ inside $M$ of length below $3$. The solution set including the parameter $\lambda\in[0,1]$ is compact. Indeed vectors are bounded and limits give segments in the closed disk by smooth dependence on the ambient plane (the metrics are uniformly equivalent to Euclidean). Length $3$ was excluded above. To exclude contact with $r=1$, observe that
```math
r''=f_\lambda\partial_r f_\lambda\,(\theta')^2,\qquad
\partial_r f_\lambda(1,\theta)=1-\lambda\chi(\theta/h)\ge0.
```
Thus near contact $w=1-r\ge0$ satisfies $w''\le B w$ by smoothness for fixed $h$. At contact $w=w'=0$, so integrating twice on either side gives $\max w\le B\ell^2\max w/2$ on an interval of length $\ell$ starting there in either direction. Hence the contact set is open and closed, contradicting interior endpoints.

Each solution continues uniquely locally by the inverse function theorem (at zero the exponential differential is the identity), since containment in $M$ and the length bound are open conditions. Compactness thus gives finite fibers and locally constant count, equal to one at $\lambda=0$. For fixed $p$ the resulting vector $v(q)$ varies smoothly in $q$ by the same theorem. Its image is open and star-shaped by uniqueness for subsegments. Hence $\exp_p$ maps this normal domain diffeomorphically onto $M$. The Gauss lemma gives $|\operatorname{grad}(|v|)|=1$ away from $p$ since the proof of Theorem 6.9 applies along each radial segment. Integrating along any curve from $p$ after its last visit to $p$ and taking a limit gives length at least $|v(q)|$. Thus our segment minimizes, and every minimizer has length below $3$, proving uniqueness. In particular $\mathrm{conv}(0)=1$.

**Nearby centers.** Write $f=f_1$ and take $p_s=(-s,0)$ with $0<s<1/4$. The negative ray reaches the missing boundary after length $1-s$, so geodesic ball radii are at most $1-s$. Suppose $1-h/4<R\le1-s$ is such a radius. Traveling right from $p_s$ for time $R$ gives an endpoint with $1-h/2<r=R-s<1$ since $s<h/4$.

The normal Jacobi coefficient $J$ for unit angular variation from $p_s$ has initial data $(0,1)$ in a parallel frame and equals $r+s$ on the positive ray before the perturbation. Along this ray $f(r,0)$ also solves the scalar Jacobi equation by angular variation from $0$. Their constant Wronskian is therefore $fJ'-f_rJ=-s$. At the endpoint $J>0$ by the no-zeros estimate above, and $f_r=-2(1-r)/h<0$, so $J'<0$.

Even if $R=1-s$, the smooth inverse $v$ constructed above for $p=p_s$ gives local polar coordinates near this endpoint with radial variable $\rho=|v|=d_g(p_s,\cdot)$. The angular metric coefficient along the ray is $J^2$, so a unit-speed geodesic tangent to $\rho=R$ has $\rho''=J'/J<0$ at contact by the radial geodesic equation. Two sufficiently close points on opposite sides of contact therefore lie in the ball by Corollary 6.13, while the contact point does not. Their short connecting segment minimizes by the preceding result for lengths below $3$. Thus no such ball is convex. This proves $\mathrm{conv}(p_s)\le1-h/4$ as $s\downarrow0$, contradicting continuity.

**A stronger condition.** For comparison, the following variant does give continuity. Let $E(x)$ be the set of $\varepsilon\gt 0$ such that for all $y\in M$, $\delta\gt 0$ with $d_g(x,y)+\delta\le\varepsilon$ the ball $B_\delta(y)$ is a geodesically convex geodesic ball, and $c(x)=\sup E(x)$. If $\varepsilon\in E(x)$ and $0\lt \varepsilon'\lt \varepsilon$, then $\varepsilon'\in E(x)$.

*It is positive.* By Theorem 6.17 and its proof (Problem 6-5) $\varepsilon$ can be chosen uniformly for centers near $x$: the condition in Problem 6-5(b) is that $\partial_t^2\big(d_g(y,\exp_q(tv))^2\big)\gt 0$ for $q\in B_\varepsilon(y)$, $|v|=1$, $|t|\lt 2\varepsilon$, and this function depends smoothly also on $y$ and equals $2$ for $q=y$, $t=0$. So there is $\varepsilon\gt 0$ such that $B_\delta(y)$ is a geodesically convex geodesic ball for all $y$ with $d_g(x,y)\le\varepsilon$ and $\delta\le\varepsilon$. So $\varepsilon\in E(x)$.

*It is continuous.* Suppose $M$ is connected (on a disconnected $M$ consider components). Let $x,x'\in M$, $r=d_g(x,x')$, and let $\varepsilon\in E(x)$ with $\varepsilon\gt r$. If $d_g(x',y)+\delta\le\varepsilon-r$, then $d_g(x,y)+\delta\le r+d_g(x',y)+\delta\le\varepsilon$, so $B_\delta(y)$ is a geodesically convex geodesic ball. So $\varepsilon-r\in E(x')$. Hence $c(x')\ge c(x)-d_g(x,x')$ (trivially true if $c(x)\le r$). So if $c$ is infinite at one point, it is infinite everywhere; otherwise, interchanging $x$ and $x'$,

```math
|c(x)-c(x')|\le d_g(x,x'),
```

and $c$ is continuous.
