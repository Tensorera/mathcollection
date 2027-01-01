# Chapter 18 · C.

**Label:** C.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L21)

**Status:** Solved

Assume $a<b$. Let $J\alpha=\zeta_\alpha$. The defining interval and endpoint formulas in Example 8K are linear in $\alpha$, and uniqueness of the resulting measure makes $J$ linear. Thus $\sigma(\alpha)=\|J\alpha\|$ is a pseudonorm. Constants give zero, so this is also well-defined if $\mathcal V$ denotes bounded-variation functions modulo constants.

Replace $\alpha(t)$ at interior points by its right limit and leave both endpoints fixed. The resulting function has the same Stieltjes measure. Its normalized cumulative representative is

$$\gamma(a)=0,\qquad \gamma(t)=\alpha(t+)-\alpha(a)\ (a<t<b),\qquad \gamma(b)=\alpha(b)-\alpha(a).$$

Indeed $\gamma(t)=\zeta_\alpha([a,t])$ for $t>a$. Thus $J\alpha=0$ precisely when $\alpha(b)=\alpha(a)$ and $\alpha(t+)=\alpha(a)$ at every interior point. Equivalently, both one-sided limits wherever defined and both endpoint values equal a common constant $c$, while isolated or countably many interior point values can differ from $c$ subject to bounded variation. To see the left-limit assertion take right-limit values at points increasing to the desired point. The deviations have absolutely summable magnitudes, since the sum of twice their magnitudes over any finite collection is bounded by the total variation using disjoint small intervals around those points. Conversely absolutely summable interior deviations from $c$ give bounded variation and zero Stieltjes measure. Modulo constants take $c=0$.

Example A gives surjectivity of $J$ onto all complex Borel measures on the interval. Write $N=\ker J$. The induced map $\mathcal V/N\to\mathcal M([a,b])$ is an isometry for the norm induced by $\sigma$. It is also isometric for the quotient of the variation norm. Indeed $\|J\alpha\|\le\operatorname{Var}(\alpha)$ by the integral estimate and Theorem 18.3, while the normalized cumulative representative $\gamma$ in the same coset has variation exactly $\|J\alpha\|$ by Example A. Taking the infimum over the coset proves equality. Composing with Riesz representation identifies the quotient isometrically with $C([a,b])^*$. On a singleton interval the variation quotient cannot represent its nonzero dual.
