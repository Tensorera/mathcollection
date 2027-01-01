# 16.4.7(1)

**Label:** 16.4.7(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L216)

The claimed interval is equivalent to $|1/p-1/2|<1/\beta$. By duality assume $p\leq2$. Split into real and imaginary parts, remove the zero-frequency term and weaken the decay exponent if necessary so that $0<\delta<1$. Put $a=2/\delta>2$.

Use the stopping-point approximations $\phi_m$ in part (a) of the proof below. They converge uniformly, have the common bound $C(1+|n|)^{-2/a}$, and for $r=2-\varepsilon$ satisfy $V_r(\phi_m)^r\leq2^{(\beta-r)m}V_\beta(\phi)^\beta$. Write $\psi_0=\phi_0$ and $\psi_m=\phi_m-\phi_{m-1}$. The same decay bound holds for these differences with a changed constant, and $V_r(\psi_m)^r\leq4\cdot2^{(\beta-r)m}V_\beta(\phi)^\beta$.

The Fourier integrability estimate of 8.7.3, or the direct dyadic argument for (16.4.19) below, gives $\|\psi_m\|_{1,1}\leq C_\varepsilon2^{b_\varepsilon m}$ with $b_\varepsilon=(\beta-2+\varepsilon)(a-2)/(2(a-2+\varepsilon))$. Plancherel gives $\|\psi_m\|_{2,2}\leq C2^{-m}$. Interpolate with $1/p=1-t/2$. Since $t>(\beta-2)/\beta$, the exponent $(1-t)b_\varepsilon-t$ is negative for sufficiently small positive $\varepsilon$. Thus the multiplier operators of the $\psi_m$ form an absolutely convergent series in operator norm. Its sum has symbol $\lim_m\phi_m=\phi$ by testing on characters. This proves the theorem for $p\leq2$ and hence for the entire stated interval.
