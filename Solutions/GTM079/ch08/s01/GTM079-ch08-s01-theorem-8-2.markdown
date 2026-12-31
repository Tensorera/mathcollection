# Theorem 8.2

**Label:** Theorem 8.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s01-the-entropy-map.tex#L75-L130)

Fix an invariant probability $\mu$, an expansive constant $c>0$ and $\epsilon>0$. At each $x$ at most countably many spheres centered at $x$ have positive $\mu$-measure, because distinct spheres are disjoint. Choose a radius below $c/3$ whose sphere is null. The corresponding open balls cover $X$. Take a finite subcover and disjointify it by subtracting all preceding balls from each successive one. The resulting finite Borel partition $\xi$ has diameter below $c$, and each atom boundary lies in the union of the ball boundaries, hence is $\mu$-null.

By Theorem 5.25 this same partition is a generator for every invariant probability $m$. Put $\xi_N=\bigvee_{j=0}^{N-1}T^{-j}\xi$. The entropy rate is the infimum of the normalized block entropies, so choose $N$ with $N^{-1}H_\mu(\xi_N)<h_\mu(T)+\epsilon/2$. Each block atom has boundary contained in a finite union of $T^{-j}\partial A$ for $A\in\xi$. These are $\mu$-null by invariance and continuity of $T$. The continuity-set criterion after Theorem 6.4 implies that the masses of all block atoms vary continuously at $\mu$ in the weak* topology. Since $-t\log t$ extends continuously to zero and the partition is finite, $m\mapsto H_m(\xi_N)$ is continuous at $\mu$.

Choose a weak* neighborhood $U$ of $\mu$ in $M(X,T)$ on which $N^{-1}H_m(\xi_N)<N^{-1}H_\mu(\xi_N)+\epsilon/2$. For $m\in U$ the generator property gives $h_m(T)=h_m(T,\xi)\le N^{-1}H_m(\xi_N)<h_\mu(T)+\epsilon$. This proves upper semicontinuity. Choosing a continuity partition at the outset supplies a direct alternative to perturbing the partition in the source proof.
