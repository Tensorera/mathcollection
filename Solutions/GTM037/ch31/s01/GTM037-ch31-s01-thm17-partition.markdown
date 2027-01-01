# Theorem 31.17 — Homogeneous sets and monotone well-orders

**Label:** Theorem 31.17. — (iv) ⇒ (v) ⇒ (vi)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L502)

**Status:** Solved

For a binary coloring of $[m]^2$ put $M_\alpha=\{\beta\ne\alpha:c(\{\alpha,\beta\})=0\}$. Generate the $m$-complete field of subsets of $m$ from these sets and all singletons. It has size $m$. Indeed $m^{<m}=m$ by regularity and the strong-limit property, so closing under complements and $<m$ unions through $m$ stages adds at most $m$ elements and regularity ensures closure at the union. The co-small sets in this field form a proper $m$-complete filter. Extend it using (iv) to $U$. Every member of $U$ has size $m$.

Choose distinct $x_\alpha$ recursively. At stage $\alpha$ intersect the complements of the earlier singletons and, for each earlier $x_\beta$, whichever of $M_{x_\beta}$ and its complement belongs to $U$. This intersection belongs to $U$ and is nonempty. Among the $m$ chosen points, $m$ have the same decision about their own $M$-set. Each later point lies on the chosen side of every earlier point, so these $m$ points are homogeneous. This proves (v).

For a linear order on $T$ of size $m$, choose a well-order $\prec$ of type $m$. Color each pair by whether its given order agrees with $\prec$. A homogeneous set of size $m$ is well-ordered in the given direction or its reverse. The two comparisons in the source’s definition of the color must use the two different orders.
