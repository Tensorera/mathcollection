# Theorem 9.7

**Label:** Theorem 9.7

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s02-properties-of-pressure.tex#L8-L100)

Write $Z_n(f,E)=\sum_{x\in E}e^{S_nf(x)}$ for a nonempty separated set at the given scale. The supremum of these sums is $P_n(T,f,\varepsilon)$.

(i) At zero potential each term is one. The separated-set entropy formula gives $P(T,0)=h(T)$.

(ii) If $f\leq g$, then every corresponding weight for $f$ is at most that for $g$. Taking suprema and rates proves monotonicity. A constant $c$ gives $Z_n(c,E)=e^{nc}|E|$, hence $P(T,c)=h(T)+c$. Compare $f$ to its minimum and maximum to get both bounds.

(iii) The bounds in (ii) show that every value is finite when $h(T)<\infty$ and every value is infinite when $h(T)=\infty$.

(iv) For $D=\|f-g\|_\infty$, the two sums on any common set differ by a multiplicative factor between $e^{-nD}$ and $e^{nD}$. The same holds for their suprema. Normalized logarithms and limsups give the fixed-scale Lipschitz estimate. Passing to zero scale gives the asserted estimate for finite pressure.

(v) For $0<t<1$, Hölder's inequality gives $Z_n(tf+(1-t)g,E)\leq Z_n(f,E)^t Z_n(g,E)^{1-t}$. Bound each factor by its supremum, then take the supremum on the left and logarithmic upper rates. The endpoint cases are equalities. Passage to the small-scale limit proves convexity of finite pressure.

(vi) Every weight is multiplied by $e^{nc}$ upon replacing $f$ by $f+c$, yielding the additive constant $c$ in the rate.

(vii) The extra orbit sum of $g\circ T-g$ is $g(T^nx)-g(x)$, bounded in absolute value by $2\|g\|_\infty$ independently of $n$. Its contribution to the normalized logarithmic rate vanishes.

(viii) The sum of the pointwise products of two positive families is at most the product of their sums. Therefore $P_n(f+g)\leq P_n(f)P_n(g)$ at each scale. Taking rates gives the result.

(ix) For positive $b_i$ normalize by $B=\sum_i b_i$. Since $0<b_i/B\leq1$, summing their $c$th powers gives $\sum_i b_i^c\leq B^c$ for $c\geq1$ and $\sum_i b_i^c\geq B^c$ for $0<c\leq1$. Apply these inequalities to each separated set and take suprema and rates. For $c<0$, first suppose pressure is finite. From (viii), $P(T,-f)\geq h(T)-P(T,f)\geq-P(T,f)$. More generally, for any invariant probability $\mu$, Theorem 9.10 gives $P(T,cf)\geq h_\mu(T)+c\int f\,d\mu\geq cP(T,f)$, since $\int f\,d\mu\leq P(T,f)$ and $c<0$. This last argument can also be obtained without the variational principle by observing that on every separated set the largest weight for $cf$ is at least the negative power of the largest weight for $f$. Thus $P_n(cf)\geq P_n(f)^c$ and taking the limsup gives a lower bound $c\liminf n^{-1}\log P_n(f)\geq cP(T,f,\varepsilon)$. For $c=0$ use $h(T)\geq0$. When entropy is infinite the positive-scalar assertions hold in extended values, the negative-scalar lower bound is automatic, and $c=0$ is read separately to avoid $0\cdot\infty$.

(x) Monotonicity gives $P(T,-|f|)\leq P(T,f)\leq P(T,|f|)$. Part (ix) with $c=-1$ gives $P(T,-|f|)\geq-P(T,|f|)$, proving the claimed absolute-value bound.
