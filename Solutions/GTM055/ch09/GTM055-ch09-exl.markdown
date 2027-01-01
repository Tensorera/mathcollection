# Chapter 9 · L.

**Label:** L.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L207-L229)

**Status:** Solved

(i) If $\mu(E)=0$, every measurable subset of $E$ is null. Thus $\zeta\ll\mu$ makes every variation partition sum on $E$ zero, proving $|\zeta|\ll\mu$. The converse follows from $|\zeta(E)|\le|\zeta|(E)$. The four positive Jordan components of the real and imaginary parts are dominated by $|\zeta|$, so have nonnegative integrable densities by Radon–Nikodym. Their corresponding linear combination $\varphi$ satisfies (10). If two densities work, the real and imaginary parts of their difference integrate to zero on all measurable sets. Testing their positive and negative sets gives equality almost everywhere. The same argument applied to the imaginary part and then the negative real part proves the real and nonnegative characterizations in both directions.

In fact $|\zeta|(E)=\int_E|\varphi|\,d\mu$. The upper bound follows from partition sums. For a simple density equality follows by its level partition. For simple $s_n\to\varphi$ in $L^1(\mu)$, the variation of the difference of the induced measures is bounded by $\int|s_n-\varphi|\,d\mu$. This proves the assertion by passage to the limit. Hence $g$ integrable for $\zeta$ gives $g\varphi\in L^1(\mu)$, and the change-of-measure identity follows first for simple $g$ by (10) and then by dominated simple approximation.

(ii) The two positive indefinite integrals are measures by monotone convergence, and at least one has finite total mass. Their difference is consequently defined and countably additive with at most one sign of infinity. Both vanish on $\mu$-null sets. Conversely choose a Hahn partition $P,N$ for $\nu$. The Jordan measures are absolutely continuous by restriction to these sets. Take nonnegative extended densities $p,q$ for them using Theorem 9.6, replacing $p$ by zero off $P$ and $q$ by zero off $N$. Define $f=p$ on $P$ and $f=-q$ on $N$. One Jordan measure is finite, so one part is integrable, and (11) follows. Any other density gives Jordan parts by integrating its positive and negative parts, since those are supported on disjoint sets. Uniqueness of Jordan measures and their densities proves uniqueness of $f$. Finally $|\nu|$ has density $|f|$, so $\int|gf|\,d\mu<\infty$ for integrable $g$. Apply the positive change-of-measure formula on each Hahn set and subtract to obtain $\int g\,d\nu=\int gf\,d\mu$, with $0\cdot\infty=0$.
