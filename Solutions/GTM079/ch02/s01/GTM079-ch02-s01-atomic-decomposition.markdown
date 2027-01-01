# Remark after Theorem 2.1

**Label:** Remark after Theorem 2.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s01-point-maps-and-set-maps.tex#L14-L18)

For each $k\ge1$ at most $k$ points have mass at least $1/k$. Their countable union is exactly the set $D$ of points of positive mass. Enumerate these points as $x_j$, with weights $p_j$, allowing a finite or empty list. Put $s=1-\sum_jp_j$.

The complement $Y=X\setminus D$ is a countable intersection of open sets in the complete separable metric space $X$, hence Polish in a compatible complete metric and with the inherited Borel sigma-algebra. If $s>0$, the probability $s^{-1}m|_Y$ has no points of positive mass. Apply Theorem 2.1 and then scale the interval by $t\mapsto st$. This identifies $m|_Y$ modulo null sets with ordinary Lebesgue measure on $[0,s]$. Map $x_j$ to a distinct point $y_j$ of weight $p_j$. Combining the maps on the disjoint pieces gives the required isomorphism.

If $s=0$, discard the null complement and the zero-length interval. The same construction applies to completed spaces because an isomorphism and its inverse send measurable null sets to measurable null sets on their full-measure domains, so both maps remain measurable after completion.
