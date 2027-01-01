# Chapter 11 · T.

**Label:** T.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L197)

**Status:** Solved

For $p>0$ let $S_p(x)=\sum_\gamma\|x_\gamma\|^p$, understood as the supremum of finite subsums. For $s,t\ge0$, $(s+t)^p\le C_p(s^p+t^p)$ with $C_p=1$ if $p\le1$ by subadditivity of that power, and $C_p=2^{p-1}$ if $p\ge1$ by convexity. Thus $S_p(x+y)\le C_p(S_p(x)+S_p(y))$ and $S_p(ax)=|a|^p S_p(x)$, proving linearity of $\mathcal K_p$.

For $p\ge1$, finite Minkowski applied to the coordinate norms on each finite index set $J$ gives $(\sum_{\gamma\in J}\|x_\gamma+y_\gamma\|^p)^{1/p}\le S_p(x)^{1/p}+S_p(y)^{1/p}$. Taking the supremum gives the triangle inequality. Definiteness and absolute homogeneity are immediate, so $S_p^{1/p}$ is a norm.

Suppose each factor complete. A Cauchy sequence $x^{(n)}$ has coordinate limits $x_\gamma$ because coordinate differences are bounded by the norm distance. Given $\varepsilon>0$ take $N$ so all late norm distances are below $\varepsilon/2$. For fixed $n\ge N$ and finite $J$, let $m\to\infty$ in the finite sum of $\|x^{(n)}_\gamma-x^{(m)}_\gamma\|^p$ over $J$. The limit is at most $(\varepsilon/2)^p$. The supremum over $J$ gives $S_p(x^{(n)}-x)\le(\varepsilon/2)^p$. Thus $x$ belongs to the manifold by linearity and is the norm limit. Conversely each coordinate embeds isometrically as the closed manifold of families supported there, proving its completeness when the full space is complete.

For $0<p<1$ the displayed root need not satisfy the triangle inequality, but $d(x,y)=S_p(x-y)$ is an invariant metric by the inequality with $C_p=1$. The identical finite-subsum argument with a bound $\varepsilon/2$ on $S_p$ proves completeness for this metric exactly when every factor is complete. The scalar sequence space in the parenthesis is $\ell_p$, which is a Banach space in the displayed norm for $p\ge1$.
