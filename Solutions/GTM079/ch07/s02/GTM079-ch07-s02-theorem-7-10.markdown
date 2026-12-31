# Theorem 7.10

**Label:** Theorem 7.10

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-remarks.tex#L259-L344)

(i) Let $m$ be a positive integer. For fixed nonempty compact $K$ and resolution $\varepsilon$, put $a_n=\log r_n(\varepsilon,K,T)$. This sequence is nondecreasing because the orbit metrics increase with $n$. Consequently $\limsup_n a_{mn}/(mn)=\limsup_j a_j/j$. Indeed for $mn\le j<m(n+1)$ one has $a_j/j\le a_{m(n+1)}/(mn)$, and the reverse upper-limit inequality follows by restriction to a subsequence.

Observing only multiples of $m$ gives $r_n(\varepsilon,K,T^m)\le r_{mn}(\varepsilon,K,T)$. Thus $r(\varepsilon,K,T^m)\le m r(\varepsilon,K,T)$. Conversely uniform continuity of $I,T,\ldots,T^{m-1}$ gives $\delta>0$ such that $d(x,y)\le\delta$ implies $d(T^jx,T^jy)\le\varepsilon$ for $0\le j<m$. An $(n,\delta)$-spanning set for $T^m$ therefore spans the full $mn$ observations for $T$ at radius $\varepsilon$. This gives $m r(\varepsilon,K,T)\le r(\delta,K,T^m)$. Taking the resolution suprema proves $h(T^m;K)=m h(T;K)$ and then $h_d(T^m)=m h_d(T)$.

(ii) In the maximum metric the product map is uniformly continuous by taking the smaller of the two coordinate input tolerances. Its orbit metric is the maximum of the coordinate orbit metrics. For compact $K_i\subset X_i$, products of spanning sets span $K_1\times K_2$, giving

$r_n(\varepsilon,K_1\times K_2,T_1\times T_2)\le r_n(\varepsilon,K_1,T_1)r_n(\varepsilon,K_2,T_2)$.

Taking normalized logarithms and using the upper-limit inequality for sums gives $h(T_1\times T_2;K_1\times K_2)\le h(T_1;K_1)+h(T_2;K_2)$. Every compact $K$ in the product lies in the product of its compact projections. Monotonicity and the supremum over $K$ give the required upper bound.

Suppose $X_1$ is compact. Products of separated sets are separated for the maximum orbit metric. For every nonempty compact $K_2$ this gives $s_n(\varepsilon,X_1\times K_2)\ge s_n(\varepsilon,X_1)s_n(\varepsilon,K_2)$, with the corresponding maps understood. Taking the upper limit of the normalized logarithms gives a lower bound by the lower limit of the first factor's normalized logarithm plus the upper limit of the second's. Letting $\varepsilon\downarrow0$, Theorem 7.9 for $X_1$ and Remark (9) for $K_2$ give $h(T_1\times T_2;X_1\times K_2)\ge h_{d_1}(T_1)+h(T_2;K_2)$. Supremizing over $K_2$ proves equality. The same argument exchanges the factors when $X_2$ is compact. All logarithmic quantities are nonnegative, so the lower bound also handles infinite entropy.
