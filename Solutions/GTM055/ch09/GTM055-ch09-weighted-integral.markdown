# Chapter 9 · Weighted integral

**Label:** it is a routine chore to verify that $L_{f}$ is, in fact, a Lebesgue integral on $(X, \mathbf{S})$

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L399-L405)

**Status:** Solved

Give $gf$ the value zero off $F=\{f<\infty\}$ for $g$ in the stated space $M_0$. Multiplication by $f$ there is linear, commutes with absolute values and preserves pointwise limits. Hence the inverse image of the integrable functions is linear, and $L_f$ is linear on it. If $|u|\le |g|$ with $u$ measurable and $g$ in the domain, then $u$ vanishes off $F$ and $|uf|\le |gf|$. Thus $u$ belongs to the domain and $|L_f(u)|\le L_f(|g|)$.

If $g_n\to g$ pointwise and $L_f(|g_n-g_m|)\to0$, then $g$ is measurable, vanishes off $F$, and $g_nf\to gf$ pointwise with $\int|g_nf-g_mf|\,d\mu\to0$. The second Lebesgue integral axiom for $\mu$ gives integrability of $gf$ and $L_f(g_n)\to L_f(g)$. This verifies both axioms. The imposed pointwise vanishing condition should be retained in this verification even if $X\setminus F$ happens to be null.
