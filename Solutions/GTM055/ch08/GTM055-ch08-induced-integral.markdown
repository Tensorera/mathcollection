# Chapter 8 · Induced integral

**Label:** it is a routine chore to verify that $L_{0}$ is a Lebesgue integral on $(Y, T)$

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L403-L411)

**Status:** Solved

Write $Tf=f\circ\Phi$. This operation is linear, preserves measurability, absolute values, pointwise inequalities of real functions and pointwise limits. Hence the inverse image under $T$ of the integrable functions is a linear space. If $|g|\le |f|$ with $g$ measurable and $f$ in this domain, then $|Tg|\le |Tf|$, so $Tg$ is integrable and $|L_0(g)|\le\int |Tf|\,d\mu=L_0(|f|)$. This proves the first axiom. If $f_n\to g$ pointwise and $L_0(|f_m-f_n|)\to0$, then $Tf_n\to Tg$ pointwise and $\int|Tf_m-Tf_n|\,d\mu\to0$. The second axiom on $X$ gives integrability of $Tg$ and convergence of the integrals to $L_0(g)$. The associated measure satisfies $v(E)=\mu(\Phi^{-1}E)$ since $T\chi_E=\chi_{\Phi^{-1}E}$, including the case of infinite measure when neither indicator is integrable.
