# Chapter 12 · G.

**Label:** G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L62-L68) · [Closed-span convention](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-part-iibanach-spaces.tex#L294)

**Status:** Solved

Necessity follows by applying $T$ to each finite combination and taking any positive $K\ge\|T\|$. Conversely the inequality defines a bounded linear map $T_0$ on the algebraic span by $T_0(\sum_i\lambda_ix_i)=\sum_i\lambda_i\varphi(x_i)$. Indeed subtracting two representations gives zero on the right of the norm bound and hence equality of their assigned values. The same inequality gives $\|T_0\|\le K$.

The printed sufficiency fails for an arbitrary normed target because the chapter defines the spanned subspace as the closed linear span. Take $E=\ell_2$, $M=\{e_j:j\ge0\}$ and $F=c_{00}$ with the inherited $\ell_2$ norm. Set $\varphi(e_j)=e_j$. The inequality holds with $K=1$ and the closed span is $\ell_2$. A bounded extension into $c_{00}$ composed with the inclusion into $\ell_2$ would be the identity on a dense set and hence on all of $\ell_2$. This is impossible since, for example, $(1/(j+1))_{j\ge0}$ has infinite support.

If $F$ is complete, $T_0$ extends uniquely to the closed span by taking limits of the images of approximating sequences. The bound makes these images Cauchy and their limits independent of the approximants, and it passes to the limit. For an incomplete target the same argument works precisely when the extension into its completion takes values in $F$. The original inequality alone is sufficient on the algebraic span.
