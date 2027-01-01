# 16.4.2 (convexity for kernels)

**Label:** 16.4.2 (convexity for kernels)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L80)

Put $M_j=\|A\|_{p_j,q_j}$. On bounded inputs the common linear operator $Tf=A*f$ satisfies $\|Tf\|_{q_j}\leq M_j\|f\|_{p_j}$ for $j=0,1$. The endpoint outputs agree as distributions, so this is a single operator to which Riesz–Thorin applies. It gives $\|Tf\|_q\leq M_0^{1-t}M_1^t\|f\|_p$ with the stated reciprocal exponents.

If $p<\infty$, extend the estimate by approximating in $L^p$ with polynomials. Fourier coefficient convergence identifies the extended output with $A*f$. If $p=\infty$, every input is already in the original domain. Thus $A\in\mathfrak m(p,q)$ with the stated bound. At $t=0,1$ use the corresponding given estimate directly. If an endpoint norm vanishes, testing on characters gives $A=0$, making the conclusion immediate.
