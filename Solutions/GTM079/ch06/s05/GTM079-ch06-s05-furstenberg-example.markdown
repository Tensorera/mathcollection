# §6.5 — Furstenberg’s minimal torus example

**Label:** §6.5 — Furstenberg’s minimal torus example

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s05-unique-ergodicity.tex#L56)

Here is a construction of the stated type. Work additively on $\mathbb T^2$. Choose irrational $\alpha$ and strictly increasing positive integers $q_j$ with $|e^{2\pi iq_j\alpha}-1|<2^{-j}$, possible by density of the irrational rotation. The series $h(x)=\sum_{j\ge1}j^{-1}\cos(2\pi q_jx)$ converges in $L^2$ by orthogonality. It has no continuous representative. Its Fejér sums at zero are $\sum_{q_j\le N}(1-q_j/(N+1))/j$, which tend to infinity because every fixed initial segment tends to its harmonic sum and all terms are nonnegative. Fejér sums of a continuous function are uniformly bounded.

The difference $g(x)=h(x+\alpha)-h(x)$ has a continuous representative because the series of differences converges uniformly by the choice of $q_j$. Also $\int g=0$. Define $T(x,y)=(x+\alpha,y+g(x))$ modulo one. It is a homeomorphism, with inverse obtained by subtracting $\alpha$ and then the corresponding fiber increment. Fubini and translation invariance show that it preserves Haar measure. The measurable function $e^{2\pi i(y-h(x))}$ is invariant almost everywhere and nonconstant, so Haar measure is not ergodic. In particular $T$ is not uniquely ergodic.

To prove minimality, first exclude any continuous circle-valued $b$ solving $b(x+\alpha)=e^{2\pi ikg(x)}b(x)$ for a positive integer $k$. Write $b(x)=e^{2\pi i(dx+u(x))}$ with integer degree $d$ and continuous periodic real $u$. The equation says $d\alpha+u(x+\alpha)-u(x)-kg(x)$ is a constant integer by connectedness. Integrating gives $d\alpha$ equal to that integer, so irrationality forces $d=0$ and the integer zero. Then $u-kh$ is invariant almost everywhere under the ergodic irrational rotation, hence constant almost everywhere. This contradicts the absence of a continuous representative for $h$.

Now take a nonempty minimal subset $M$ of the skew product. Its projection is the whole base by minimality of the rotation. Fiber translations commute with $T$, so each vertical translate of $M$ is minimal. Two such translates are disjoint or equal, since their intersection would be closed and invariant. Let $H$ be the closed subgroup of vertical translations preserving $M$. Each fiber $M_x$ is one coset of $H$, because any difference of two points in that fiber gives a translate intersecting $M$. If $H$ is proper, it is the finite group of $k$th roots of unity in additive notation for some $k\ge1$. The function $b(x)=e^{2\pi iky}$ for $y\in M_x$ is well defined and continuous, since its graph is the compact image of $M$ under $(x,y)\mapsto(x,e^{2\pi iky})$. Invariance gives exactly the excluded equation. Hence $H$ is the whole circle, $M=\mathbb T^2$, and $T$ is minimal. In multiplicative notation the cocycle is the continuous function $e^{2\pi ig(x)}$ requested in the source.
