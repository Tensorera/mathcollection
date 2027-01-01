# 16.8.1 (uniqueness of the components)

**Label:** 16.8.1 (uniqueness of the components)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s08-direct-sum-decompositions-and-idempotent-multipliers.tex#L30)

For each $i$ set $S_i=\{n:e_n\in V_i\}$. If $u\in V_i$, then $e_n*u=\widehat u(n)e_n\in V_i$, because the convolution is a norm limit of linear combinations of translates of $u$. Thus $\widehat u$ vanishes off $S_i$. Pairwise trivial intersections of the subspaces make the sets $S_i$ disjoint.

If $f=\lim_r\sum_{i\in I_r}f_i$ and $n\in S_j$, continuity of the $n$th coefficient gives $\widehat f(n)=\widehat f_j(n)$ since all other components vanish there and eventually $j\in I_r$. Off $S_j$, $\widehat f_j$ vanishes. Hence $\widehat f_j=1_{S_j}\widehat f$, uniquely determining every component by Fourier uniqueness.
