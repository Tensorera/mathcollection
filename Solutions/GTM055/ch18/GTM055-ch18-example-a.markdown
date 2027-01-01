# Chapter 18 · Example A.

**Label:** Example A.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L498-L524)

**Status:** Solved

For $a<b$ define $\alpha_\xi(a)=0$ and $\alpha_\xi(t)=\xi([a,t])$ for $t>a$. For every partition its increments are the measures of $[a,t_1]$ and the succeeding half-open intervals $(t_{j-1},t_j]$. Their absolute values sum to at most $|\xi|([a,b])$, proving bounded variation. Continuity of a finite measure along decreasing intervals gives right continuity at every interior point. The interval formulas of Example 8K show that the Stieltjes measure of $\alpha_\xi$ agrees with $\xi$ on these generating intervals and hence everywhere. Consequently $\int f\,d\xi=\int_a^b f\,d\alpha_\xi$ for continuous $f$.

The correspondence is linear. The interval is metrizable, so all complex Borel measures here are regular. Theorem 18.3 and the variation bound for Stieltjes integrals give

$$\|\xi\|=\sup_{\|f\|_\infty\le1}\left|\int_a^b f\,d\alpha_\xi\right|\le\operatorname{Var}(\alpha_\xi)\le\|\xi\|.$$

Hence the correspondence is isometric and its image is closed. Conversely, if $\beta$ has bounded variation and is right-continuous in the interior, its Stieltjes measure $\zeta_\beta$ satisfies $\alpha_{\zeta_\beta}(t)=\beta(t)-\beta(a)$ for $t>a$, also at $a$ by normalization. Thus the image consists exactly of such functions vanishing at $a$. Restricting Stieltjes integration to this image gives the claimed onto isometry with $C([a,b])^*$. On the full unnormalized space variation alone is a seminorm unless constants are excluded or an initial-value term is included. The normalization removes this issue. For a singleton interval the displayed cumulative construction loses its sole atom, so the stated identification in this form requires $a<b$.
