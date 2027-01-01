# Theorem 9.4

**Label:** Theorem 9.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s02-remarks.tex#L28-L110)

Parts (v) and (vii) omit logarithms. Literally they fail on a singleton with $f=1$, with the identity map and constant cover sequence $\alpha_k=\{X\}$ of mesh zero. Every spanning set and every nonempty separated set is $X$, so $P(T,f)=1$ by Definition 9.3. Both unlogged weights are $e^n$, whose quotient by $n$ diverges. The following proves all eight formulas with those logarithms restored.

We first verify the scale limit without relying on the same-scale assertion of Remark (14). Put $\omega(t)=\sup_{d(x,y)\le t}|f(x)-f(y)|$, which tends to zero by uniform continuity. A maximal separated set spans at the same radius (compactness bounds its size). Assigning each $t$-separated point in the orbit metric to a spanning center within $t/2$ is injective by the triangle inequality and changes $S_nf$ by at most $n\omega(t/2)$. Summing weights and taking extrema gives

$$Q_n(T,f,t)\le P_n(T,f,t)\le e^{n\omega(t/2)}Q_n(T,f,t/2).$$

Taking normalized logarithmic upper limits and then letting $t\downarrow0$ proves Theorem 9.1 by Definition 9.3.

Let $L(\alpha)=\lim_n n^{-1}\log p_n(T,f,\alpha)$ as in Lemma 9.3. Indeed, joining an $n$-subcover with the $T^{-n}$ pullback of a $k$-subcover gives an $(n+k)$-subcover. On each nonempty intersection the weight is bounded by the product of the two suprema since $S_{n+k}f=S_nf+S_kf\circ T^n$. Thus $p_{n+k}\le p_np_k$ after summing and taking infima, and subadditivity gives the limit (all weights are at least $e^{n\min f}$ at time $n$). Write $l^-(\alpha),l^+(\alpha)$ for the lower and upper limits of $n^{-1}\log q_n$. If the mesh of $\alpha$ is at most $t$, each join member contains at most one $t$-separated point of a given separated set in $d_n$, and $S_nf$ varies there by at most $n\omega(t)$. Hence $P_n(T,f,t)\le p_n$ and $q_n\le p_n\le e^{n\omega(t)}q_n$ by summing over finite subcovers. Consequently

$$P(T,f,t)\leq L(\alpha),\qquad L(\alpha)-\omega(t)\leq l^-(\alpha)\leq l^+(\alpha)\leq L(\alpha).$$

For an arbitrary open cover $\alpha$, choose $r>0$ so small that every closed radius-$r$ ball is contained in a cover member. Such an $r$ exists by the Lebesgue number lemma. For each center $z$ of a finite spanning set choose $A_i\in\alpha$ containing the closed $r$-ball about $T^iz$. Then $\bigcap_{i<n}T^{-i}A_i$ (indices starting at zero) contains the closed orbit ball about $z$, and its infimum weight is at most $e^{S_nf(z)}$. These intersections cover $X$. Infinite spanning sets have infinite weight, so taking infima gives $q_n(T,f,\alpha)\leq Q_n(T,f,r)$, hence $l^+(\alpha)\leq P(T,f)$. Thus, uniformly over all covers of mesh at most $t$,

$$P(T,f,t)-\omega(t)\leq l^-(\alpha)\leq l^+(\alpha)\leq L(\alpha)\leq P(T,f)+\omega(t).$$

Theorem 9.1 and $\omega(t)\to0$ now give (i), (iii) and (iv) on taking suprema over such covers, which exist at every $t>0$ by using open balls of radius $t/3$. They give (ii) and corrected (v) on taking any sequence whose mesh tends to zero. The upper bound $l^+(\alpha)\leq P(T,f)$ for every cover, together with (iv), proves (vi). These arguments also work when pressure is infinite by the common lower bound.

For (vii) and (viii) let $\alpha_\varepsilon$ consist of all open radius-$2\varepsilon$ balls. Its mesh is at most $4\varepsilon$, and every closed radius-$\varepsilon$ ball is in one of its members. Thus

$$q_n(T,f,\alpha_\varepsilon)\leq Q_n(T,f,\varepsilon)\leq P_n(T,f,\varepsilon).$$

Taking normalized logarithmic lower limits gives a common lower bound $l^-(\alpha_\varepsilon)$ tending to $P(T,f)$. The corresponding upper limits for $Q_n$ and $P_n$ tend to pressure by Definition 9.3 and Theorem 9.1. Squeezing proves corrected (vii) and (viii).
