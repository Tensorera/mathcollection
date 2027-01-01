# Lemma 4.2.

**Label:** Lemma 4.2.

[Source](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch03-s04-cech-cohomology.tex#L123-L153)

**Status:** Solved

Fix $x\in U_j$. Represent a germ $\alpha_x$ of degree $p$ on a neighborhood $V\subseteq U_j$. Define $k\alpha$ by inserting $j$ at the front of each tuple, using the alternating convention of Remark 4.0.1. This is well defined on $V$ because intersecting further with $U_j$ does not change $V$. Restriction commutes with insertion, so it gives an operator on germs even when the cover is infinite.

For $I=(i_0,\ldots,i_p)$, on the common intersection inside $V$ we have $(dk\alpha)_I=\sum_{a=0}^p(-1)^a\alpha_{j,i_0,\ldots,\widehat{i_a},\ldots,i_p}$. The formula for $(kd\alpha)_I=(d\alpha)_{j,i_0,\ldots,i_p}$ has first summand $\alpha_I$ and all the displayed summands with signs $(-1)^{a+1}$. Thus $(dk+kd)\alpha=\alpha$ for $p\ge1$. The identity also holds when $j$ already occurs in the tuple by the alternating convention.

A positive-degree cocycle is consequently the coboundary of its image under $k$. At degree zero the kernel is the compatible families of local sections, which glue uniquely by the sheaf axiom. This proves exactness of the augmented sheaf complex on every stalk.
