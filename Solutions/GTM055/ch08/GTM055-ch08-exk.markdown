# Chapter 8 · K.

**Label:** K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L111-L129)

**Status:** Solved

Refining a partition splits each nonnegative increment of $f$ into nonnegative increments of the same total. Suprema can only decrease on the new intervals and infima can only increase. Thus the upper net decreases and the lower net increases. Both are bounded in absolute value by $\|g\|_\infty(f(b)-f(a))$. Their limits are the infimum of the upper sums and supremum of the lower sums. A common refinement shows every lower sum is bounded by every upper sum.

For $u<v$ consecutive nodes, allocate to $[u,v]$ the restriction of $\mu_f$ to $(u,v)$, together with mass $f(u+)-f(u)$ at $u$ and $f(v)-f(v-)$ at $v$. This positive measure has mass $f(v)-f(u)$. Summing all the allocations gives $\mu_f$ because the two contributions at each interior node add to its jump and the endpoint contributions are exactly the endpoint masses. Integrating the bounds $m_i\le g\le M_i$ against each allocation and summing gives $d_{\mathcal P}\le\int g\,d\mu_f\le D_{\mathcal P}$. Pass to the limits. Equal limits force equality with the integral. The degenerate interval has all quantities zero.
