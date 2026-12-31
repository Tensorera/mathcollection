# Chapter 9 · N.

**Label:** N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L245-L271)

**Status:** Solved

(i) The one-interval condition gives uniform continuity. For tolerance one choose $\delta$ from absolute continuity and cut $[a,b]$ into finitely many intervals of length below $\delta$. On each such interval every partition has increment sum below one. Refining arbitrary partitions by the fixed cuts proves bounded variation. For disjoint intervals of sufficiently small total length, choose partitions in each and apply absolute continuity to all their open pieces simultaneously. Taking suprema shows that the sum of their $L$ increments is at most the chosen tolerance, which may be taken as half the requested error. Conversely $|\alpha(d)-\alpha(c)|\le L(d)-L(c)$ gives the reverse implication.

For absolutely continuous $\alpha$, Problem 8W applies by continuity and yields $|\zeta_\alpha|=\mu_L$. A Borel Lebesgue-null set has a relative open cover of arbitrarily small length. Its countably many component intervals have total $\mu_L$ measure bounded by the absolute-continuity tolerance, first on finite families and then by monotone convergence. Endpoints contribute zero by continuity. Thus $\zeta_\alpha\ll m$, where $m$ is Lebesgue–Borel measure.

The printed converse for arbitrary bounded variation is false. On $[0,1]$ take $\alpha=\chi_{\{1/2\}}$. All one-sided limits and endpoint values are zero, so $\zeta_\alpha=0$, although $\alpha$ is discontinuous. Problem 8W requires interior right continuity. With that normalization, $\zeta_\alpha\ll m$ gives an integrable density $p$ by L and $\alpha(t)-\alpha(a)=\zeta_\alpha([a,t])=\int_a^t p\,dm$ for $t>a$. The integral is absolutely continuous by the estimate in (ii). Thus the converse holds under that normalization, and in general recovers the normalized representative.

(ii) The forward implication follows from the preceding density argument because absolutely continuous functions are continuous. Conversely, for $\beta\in L^1$ choose $K>0$ so $\int_{\{|\beta|>K\}}|\beta|<\varepsilon/2$. The sum of absolute increments in (13) is bounded by $K$ times the total length plus this tail, hence is below $\varepsilon$ when the length is below $\varepsilon/(2K)$.

To identify the derivative first take $\beta\ge0$ and subtract the initial constant. The primitives $\alpha_n$ of $\beta\wedge n$ are Lipschitz, with derivative $\beta\wedge n$ almost everywhere by 8Y. Each $\alpha-\alpha_n$ is increasing. At common differentiability points, a full-measure set by the monotone differentiation theorem and countability, $\alpha'\ge\alpha_n'=\beta\wedge n$. Hence $\alpha'\ge\beta$ almost everywhere. Theorem 8.13 gives $\int_a^b\alpha'\le\alpha(b)-\alpha(a)=\int_a^b\beta$, forcing equality almost everywhere. This proves the identity of the primitives on every initial interval and the vanishing of the integral of their derivative difference on every measurable set. Apply the result separately to the four nonnegative parts of a complex $\beta$ and combine.

(iii) Both factors are bounded. Each product increment is bounded in modulus by $\|\alpha\|_\infty|\Delta\beta|+\|\beta\|_\infty|\Delta\alpha|$, proving absolute continuity of the product by summation. The ordinary product rule holds at common differentiability points, hence almost everywhere. Integrating it by (ii) gives $\int_a^b\alpha\beta'=\alpha(b)\beta(b)-\alpha(a)\beta(a)-\int_a^b\beta\alpha'$.
