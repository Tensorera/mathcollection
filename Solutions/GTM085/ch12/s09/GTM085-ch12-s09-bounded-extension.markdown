# 12.9.9(2) (bounded case)

**Label:** 12.9.9(2) (bounded case)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s09-the-theorem-of-marcel-riesz.tex#L170-L180) · [Bounded approximation step](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s09-the-theorem-of-marcel-riesz.tex#L207-L211)

Assume (12.9.10) for trigonometric polynomials and let $f\in L^\infty$. Put $p_N=\sigma_Nf$. The Fejér kernels give $\|p_N\|_\infty\leq\|f\|_\infty$, $p_N\to f$ almost everywhere and $p_N\to f$ in $L^2$. The multiplier of $H$ has modulus at most one, so $\|H*p_N-H*f\|_1\leq\|H*p_N-H*f\|_2\leq\|p_N-f\|_2\to0$ on normalized measure. Therefore the left sides converge in the asserted inequality.

The function $s\mapsto s\log^+s$, defined as zero at zero, is continuous and bounded on $[0,\|f\|_\infty]$. Dominated convergence gives $\int|p_N|\log^+|p_N|\,dm\to\int|f|\log^+|f|\,dm$. Passing to the limit proves $\|H*f\|_1\leq A\int|f|\log^+|f|\,dm+B$ with the same constants.
