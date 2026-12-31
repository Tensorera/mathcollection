# Theorem 9.2

**Label:** Theorem 9.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s01-topological-pressure.tex#L128-L138)

(i) Use the Lebesgue-number convention that each open ball of radius $\delta$ lies in a member of $\alpha$. Given an $(n,\delta/2)$-spanning set $F$, choose for each $x\in F$ and $0\leq j<n$ a member $U_{x,j}$ containing the radius-$\delta/2$ closed ball around $T^jx$. Then $B_x=\bigcap_jT^{-j}U_{x,j}$ contains the corresponding closed orbit ball and contains $x$. The $B_x$ cover $X$. Their lower weights are at most $e^{S_nf(x)}$, so after discarding duplicates and taking the spanning infimum we obtain $q_n(T,f,\alpha)\leq Q_n(T,f,\delta/2)$. Remark (11) supplies the second inequality. If a Lebesgue number is defined only for sets of diameter strictly below it, use a strictly smaller spanning radius in this argument or choose the Lebesgue number with slack.

(ii) An element of $\bigvee_{j=0}^{n-1}T^{-j}\gamma$ has orbit diameter at most $\varepsilon$. It contains at most one point of an $(n,\varepsilon)$-separated set $E$. In any finite subcover assign each point of $E$ to a containing member. The assignment is injective and the selected point's weight is bounded by that member's supremum weight. Summing, taking the separated supremum and then the subcover infimum gives $P_n(T,f,\varepsilon)\leq p_n(T,f,\gamma)$. Again $Q_n\leq P_n$ gives the other inequality.
