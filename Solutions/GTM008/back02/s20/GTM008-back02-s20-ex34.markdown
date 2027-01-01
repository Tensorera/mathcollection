# 34.

[Problem List, Section 20](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s20-problem-list-section-20.tex#L10) · [Definition 20.1](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch20-weak-distributive-laws.tex#L8)

**Status:** Solved

Let $\kappa=\omega_\alpha$ with $\operatorname{cf}(\kappa)>\omega$ as in the definition. A sufficient condition is c.c.c. of $P$. An equivalent condition using only the order is the following bounded refinement property.

For every $p$ and every array of downward closed sets $D_{n\xi}\subseteq[p]$ with $n<\omega$, $\xi<\kappa$, assume $\bigcup_{\xi<\kappa}D_{n\xi}$ is dense below $p$ for every $n$. Then there exist $q\le p$ and $\eta<\kappa$ such that $\bigcup_{\xi\le\eta}D_{n\xi}$ is dense below $q$ for every $n$.

To see sufficiency of c.c.c., for each row choose a maximal antichain in its dense union. It is predense below $p$, since otherwise an extension incompatible with it could be refined into that union. Each antichain is countable. Choose for each member an index witnessing its membership, and bound all indices in the countably many rows by a single $\eta<\kappa$. Downward closure and predensity give the property with $q=p$.

For equivalence put $r(D)=\operatorname{int}\overline D$. For a down-set $D$, $p\in r(D)$ means $D$ is dense below $p$. Regularizing the union of any family of open sets gives the join of their regularizations, since each regularization is contained in the regularization of the union. Meets of regular opens in this order topology are intersections.

Assume WDL and use $b_{n\xi}=r(D_{n\xi})$. Then $p$ belongs to the meet of row joins. By the remark following Definition 20.1, the other side is the join over $\eta<\kappa$ of the meets of the truncated row joins. The join criterion gives an extension $q$ in one such meet, exactly the property above.

Conversely, given regular opens $b_{n\xi}$ and $p$ in the meet of their row joins, apply the property to $D_{n\xi}=b_{n\xi}\cap[p]$. Obtain $q\le p$ in one of the truncated meets. The same reasoning works below every extension of $p$, so the union of the truncated meets is dense below $p$. Thus $p$ belongs to their join. The reverse inequality is immediate from rowwise inclusion, proving WDL.
