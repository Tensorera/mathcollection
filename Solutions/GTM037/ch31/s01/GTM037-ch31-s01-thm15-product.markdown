# Theorem 31.15 — Compactness of products

**Label:** Theorem 31.15. — (iv) ⇒ (v) ⇒ (vi)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L313)

**Status:** Solved

First derive regularity from (iv). If $m$ were singular, every $m$-complete filter would be $m^+$-complete by grouping $m$ indices into $\operatorname{cf}(m)$ smaller blocks. The co-small filter on $m^+$ is $m^+$-complete by regularity of $m^+$. An extension furnished by (iv) would be a nonprincipal $m^+$-complete ultrafilter on $m^+$, contradicting 31.14. Thus $m$ is regular.

Let $Y=\prod_i X_i$ have the $m$-product topology. Empty factors are immediate. To prove compactness, take closed sets with every $<m$ subfamily having nonempty intersection. Their $<m$ intersections generate a proper $m$-complete filter by regularity. Extend it to an $m$-complete ultrafilter $U$ using (iv). Each coordinate image ultrafilter $U_i$ is $m$-complete. It has a limit $x_i$ in $X_i$. Otherwise choose at every point an open neighborhood outside $U_i$. A subcover of size $<m$ would have complements in $U_i$ with empty intersection. Thus every neighborhood of $x_i$ belongs to $U_i$.

A basic neighborhood of $x=(x_i)$ in the $m$-product is an intersection of fewer than $m$ coordinate neighborhoods, using regularity to flatten repeated intersections. It belongs to $U$ by completeness, so $U$ converges to $x$. Every original closed set belongs to $U$ and therefore contains $x$. This proves (v). The ordinary product topology is coarser, so every ordinary open cover is also an $m$-product open cover. This gives (vi).
