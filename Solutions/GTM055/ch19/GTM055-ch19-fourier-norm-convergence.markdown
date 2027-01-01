# Chapter 19 · Fourier norm convergence

**Label:** Fourier norm convergence

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L483)

**Status:** Solved

For $1<p<\infty$ invoke the M. Riesz projection theorem on the circle, which gives a bounded projection $P_+$ onto nonnegative frequencies in $L_p$. Let $M_kf(z)=z^kf(z)$. On trigonometric polynomials, and hence by density on $L_p$, we have $s_N=M_{-N}P_+M_N-M_{N+1}P_+M_{-N-1}$. Modulation is isometric, so $\|s_N\|\le2\|P_+\|$. For any polynomial $h$, eventually $s_Nh=h$, and then $\|s_Nf-f\|_p\le(1+2\|P_+\|)\|f-h\|_p$. Density proves convergence. Biorthogonality forces uniqueness.

For $p=1$ the convolution formula gives $\|s_N\|=\|D_N\|_1/(2\pi)$. The upper bound follows by integration of absolute values and the lower bound by applying $s_N$ to normalized indicators of arcs shrinking to $1$, whose images converge uniformly to $D_N/(2\pi)$ by continuity of the kernel. Summing the geometric progression gives $D_N(t)=\sin((N+1/2)t)/\sin(t/2)$. Since $\sin(t/2)\le t/2$ on $(0,\pi)$, the integral dominates $2\int_0^{(N+1/2)\pi}|\sin u|\,du/u$. Each full interval $[k\pi,(k+1)\pi]$ contributes at least $2/((k+1)\pi)$ to the latter integral before the factor two. The operator norms are therefore unbounded. Uniform boundedness supplies $f\in L_1$ with unbounded partial sums. Any basis expansion would have the same coefficients by continuity, so even the symmetric basis assertion fails there.
