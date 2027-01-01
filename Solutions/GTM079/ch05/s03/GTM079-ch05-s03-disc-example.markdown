# §5.3 — The closed unit disc example

**Label:** §5.3 — The closed unit disc example

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s04-remarks.tex#L44-L54)

For the formula printed in line 46, let $f([t])=[t^2]$ using representatives in $[0,1]$. The endpoints agree modulo one and the increasing interval homeomorphism induces a circle homeomorphism. At radius $r>0$ the angular map is $f$ followed by rotation by $1-r$. The radial map is $r\mapsto\sqrt r$. These give a continuous bijection off the origin with continuous extension fixing the origin, since the new radius tends to zero there. Compactness gives a homeomorphism of the disc.

For $0<r<1$, choose $0<a<r<b<1$ with $\sqrt a>b$. The annulus of radii in $(a,b)$ has all positive iterates outside itself, so its points wander. On the boundary $0<t<1$ decreases under squaring and tends to zero. The only boundary fixed point has angle zero.

In fact each boundary point with $0<t<1$ is wandering even in the whole disc. Choose $0<c<t<d<1$ with $d^2<c$, then $0<\epsilon<c-d^2$. Take $U=\{r>1-\epsilon,\ c<\theta<d\}$. Along forward orbits from $U$ the radial error $1-r$ remains below $\epsilon$. The first new angle is below $d^2+\epsilon<c$ and nonnegative. Every later angle remains below $c$ since $c^2+\epsilon<d^2+\epsilon<c$. No reduction modulo one occurs. Thus $T^nU\cap U=\varnothing$ for all $n>0$.

Consequently the printed map has $\Omega(T)=\{(0,0),(1,0)\}=\Omega_2(T)$. The two points are fixed. The claimed strict decrease and the diagram-based return assertion in line 54 are incompatible with the given formula. Indeed $U$ above is connected, and every sufficiently small relative ball at the given boundary point lies inside it and therefore also has no positive return. Radial convergence $r^{1/2^n}\to1$ for $0<r<1$ does not force angular winding. Even an interior point of $U$ has angles tending to zero, since after one step $\theta_n<c$ and $\theta_{n+1}\le c\theta_n+1-r^{1/2^n}$, so their limsup is at most $c$ times itself.
