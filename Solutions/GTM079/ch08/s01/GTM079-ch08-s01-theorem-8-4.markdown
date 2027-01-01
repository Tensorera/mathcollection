# Theorem 8.4 (Jacobs)

**Label:** Theorem 8.4 (Jacobs)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s01-the-entropy-map.tex#L156-L181)

(i) Let $\xi=\{A_1,\ldots,A_k\}$ be a finite Borel partition. Use the one-sided symbolic space $\Sigma=\{1,\ldots,k\}^{\mathbb N_0}$ with left shift $S$. Define the measurable itinerary $\phi(x)_j=i$ when $T^jx\in A_i$. This satisfies $\phi T=S\phi$. The one-sided indexing is important because the theorem assumes only a continuous map, while the bilateral coding printed in line 165 would require negative iterates.

For each invariant $m$, set $Q(m)=\phi_*m$. This is $S$-invariant, and the map $Q$ is Borel because the probabilities of cylinders are evaluations of $m$ on Borel sets. Such evaluations are Borel functions of $m$, first for open sets by approximation from below by continuous functions and then for all Borel sets by a monotone class argument. The coordinate-zero partition $\eta$ is a one-sided generator. Each of its length-$n$ cylinder probabilities under $Q(m)$ equals the corresponding $n$-block probability for $\xi$ under $m$. Hence $h_{Q(m)}(S)=h_m(T,\xi)$.

On the compact convex set of invariant probabilities of $S$, the function $F(\nu)=h_\nu(S)$ is affine by Theorem 8.1. It is bounded by $\log k$ and upper semicontinuous because it is the infimum over $n$ of the continuous functions $n^{-1}H_\nu(\bigvee_{j=0}^{n-1}S^{-j}\eta)$. Continuity of each block entropy follows from the cylinders being clopen. The probability $Q_*\tau$ has barycenter $Q(\mu)$, as is seen on cylinders by the ergodic decomposition formula for bounded Borel tests, then on all continuous functions by density. The affine barycenter identity proved after Theorem 8.3 applies to any representing probability. Thus

$h_\mu(T,\xi)=F(Q(\mu))=\int F(Q(m))\,d\tau(m)=\int_{E(X,T)}h_m(T,\xi)\,d\tau(m)$.

(ii) Choose finite Borel partitions $\zeta_q$ of mesh below $1/q$ by disjointifying finite small-ball covers. Put $\xi_q=\bigvee_{j=1}^q\zeta_j$. These partitions refine successively and their diameters tend to zero. For every invariant $m$, the functions $h_m(T,\xi_q)$ increase to $h_m(T)$ by refinement monotonicity and Theorem 8.3. They are Borel by the block formula in (i). Apply (i) to each $q$ and use monotone convergence to get

$h_\mu(T)=\lim_qh_\mu(T,\xi_q)=\lim_q\int h_m(T,\xi_q)\,d\tau(m)=\int_{E(X,T)}h_m(T)\,d\tau(m)$.

The two sides may both be infinite. In the last source display the integrand must vary with $m$, and the domain is the ergodic set $E(X,T)$.
