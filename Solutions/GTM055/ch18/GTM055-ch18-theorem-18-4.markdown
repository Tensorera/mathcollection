# Chapter 18 · Theorem 18.4.

**Label:** Theorem 18.4.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L420-L496)

**Status:** Solved

Let $\varphi$ be bounded and real-linear. On the positive cone put $P(f)=\sup_{0\le g\le f}\varphi(g)$. This lies between zero and $\|\varphi\|\|f\|_\infty$, and scaling gives positive homogeneity. For $f_1,f_2\ge0$, sums of admissible $g_i$ give $P(f_1)+P(f_2)\le P(f_1+f_2)$. Conversely if $0\le g\le f_1+f_2$, take $g_1=\min(g,f_1)$ and $g_2=g-g_1$. Both are continuous, $0\le g_i\le f_i$, and $g=g_1+g_2$. Taking suprema proves the reverse inequality.

Extend by $P(u-v)=P(u)-P(v)$ for nonnegative $u,v$. If $u-v=u'-v'$, then $u+v'=u'+v$, so cone additivity proves independence of representation. Adding representations gives additivity, positive scaling gives homogeneity for nonnegative scalars, and swapping the two terms gives homogeneity for negative ones. In particular this is the extension $P(f^+)-P(f^-)$. Both $P$ and $Q=P-\varphi$ are positive, since the supremum for $f\ge0$ includes $g=f$. They are bounded because a positive functional $H$ satisfies $|H(f)|\le\|f\|_\infty H(1)$.

The positive representation theorem 10.9 gives regular finite positive measures $\mu',\mu''$ for $P,Q$. Their difference $\mu$ is regular signed and represents $\varphi$. The upper norm bound is the variation inequality. For a finite Borel partition choose signs $c_j\in\{-1,1\}$ with $c_j\mu(A_j)=|\mu(A_j)|$. Choose compact subsets of the pieces missing total variation below $\varepsilon$, and continuous functions between zero and one equal to one on the corresponding compact sets with disjoint supports, by normality. Their signed sum has supremum norm at most one and its integral differs from $\sum_j|\mu(A_j)|$ by at most $2\varepsilon$. Taking the partition supremum proves $\|\varphi_\mu\|=|\mu|(X)$. This also proves uniqueness by taking differences. Linearity of integration completes the real isometric identification.
