# Chapter 17 · H.

**Label:** H.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L88-L100)

**Status:** Solved

Since $1/r=1/p+1/q$, both $p/r$ and $q/r$ exceed one and their reciprocals sum to one. Hölder applied to $|f|^r$ and $|g|^r$ gives

$$\int|fg|^r\,d\mu\le\left(\int|f|^p\,d\mu\right)^{r/p}\left(\int|g|^q\,d\mu\right)^{r/q}.$$

Taking the positive $r$th root proves the assertion even when $r<1$. If $r\ge1$, multiplication is bilinear on almost-everywhere classes and the estimate gives bilinear norm at most one in the convention of Problem 12W.

If some measurable $A$ satisfies $0<\mu(A)<\infty$, use $f=\mu(A)^{-1/p}\chi_A$ and $g=\mu(A)^{-1/q}\chi_A$. Both norms are one and $\|fg\|_r=\mu(A)^{1/r-1/p-1/q}=1$. Thus the bilinear norm is exactly one. If no finite positive-measure set exists, all finite-exponent $L_p$ spaces are zero because each positive level set of an integrable power has finite measure. The multiplication map then has norm zero. This handles the degenerate case allowed by the general measure-space hypothesis.
