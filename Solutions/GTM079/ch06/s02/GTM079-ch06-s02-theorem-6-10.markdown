# Theorem 6.10

**Label:** Theorem 6.10

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s02-invariant-measures-for-continuous-transformations.tex#L56-L134)

(i) The fixed-point set of the continuous map $\widetilde T$ is closed in the Hausdorff space $M(X)$, being the inverse image of the diagonal by $\nu\mapsto(\nu,\widetilde T\nu)$. It is compact by Theorem 6.5.

(ii) Affineness gives $\widetilde T(p\mu+(1-p)m)=p\mu+(1-p)m$ whenever both measures are invariant and $0\le p\le1$.

(iii) If $\mu$ is not ergodic, take an invariant modulo zero Borel set $E$ with $p=\mu(E)\in(0,1)$. The probabilities $\mu_1(B)=\mu(B\cap E)/p$ and $\mu_2(B)=\mu(B\cap E^c)/(1-p)$ are invariant, since replacing $E$ by $T^{-1}E$ inside an intersection does not change its measure. They differ on $E$ and $\mu=p\mu_1+(1-p)\mu_2$. Thus $\mu$ is not extreme.

Conversely suppose $\mu$ is ergodic and has such a convex representation with invariant probabilities and $0<p<1$. Both components are absolutely continuous with respect to $\mu$. For every continuous $f$, Birkhoff's theorem gives $A_nf=n^{-1}\sum_{j<n}f\circ T^j\to\int f\,d\mu$ almost everywhere for $\mu$, hence for either component $\mu_i$. Invariance and bounded convergence yield $\int f\,d\mu_i=\lim_n\int A_nf\,d\mu_i=\int f\,d\mu$. Theorem 6.2 gives $\mu_i=\mu$, proving extremality.

(iv) Distinct ergodic probabilities $\mu,m$ differ on the integral of some real continuous function $f$ by Theorem 6.2. The Borel sets on which $A_nf$ converges to the two distinct respective integrals are disjoint and have full measure for their respective probabilities by Birkhoff's theorem. This is mutual singularity.

The assertion in the source proof at line 132 that pushforward preserves singularity does not hold for an arbitrary noninjective map. For example on the one-sided fair binary shift, conditioning the product measure on the first symbol being zero or one gives mutually singular probabilities with the same pushforward. Even singularity relative to an invariant measure can fail under a continuous map, as for the constant map to a fixed point applied to a different point mass. The argument above avoids that step.
