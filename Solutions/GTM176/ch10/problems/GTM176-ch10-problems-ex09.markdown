# GTM176 · Problem 10-9

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved

Let $T=\partial_t\Gamma$, $S=\partial_s\Gamma$, $S(0,t)=V(t)$, $T(0,t)=\gamma'(t)$, $|\gamma'|=1$. As $D_sT=D_tS$ (on each strip where $\Gamma$ is smooth),

```math
\frac d{ds}L_g(\Gamma_s)=\int_a^b\frac{\langle D_tS,T\rangle}{|T|}dt,\qquad\frac{d^2}{ds^2}\Big|_0L_g(\Gamma_s)=\int_a^b\big(\langle D_sD_tS,T\rangle+|D_tS|^2-\langle D_tS,T\rangle^2\big)dt .
```

At $s=0$: $\langle D_tV,\gamma'\rangle=\frac d{dt}\langle V,\gamma'\rangle=0$, since $V$ is normal and $\gamma$ is a geodesic. $D_sD_tS=D_tD_sS+R(S,T)S$ (Proposition 7.5), $\langle R(S,T)S,T\rangle=-Rm(S,T,T,S)$, and $\langle D_tD_sS,\gamma'\rangle=\frac d{dt}\langle D_sS,\gamma'\rangle$. $D_sS$ is continuous in $t$, so the integrals over the subintervals add up to

```math
\frac{d^2}{ds^2}\Big|_0L_g(\Gamma_s)=\int_a^b\big(|D_tV|^2-Rm(V,\gamma',\gamma',V)\big)dt+\langle D_sS,\gamma'\rangle\Big|_{t=a}^{t=b}.
```

$\sigma(s)=\Gamma(s,b)$ is a curve in $M_2$ with $\sigma'(0)=V(b)$, and $D_sS(0,b)=\widetilde D_s\sigma'(0)$ is the sum of a vector tangent to $M_2$ and $\mathrm{II}_ 2(V(b),V(b))$ (Gauss formula along a curve). $\gamma'(b)\perp T_{\gamma(b)}M_2$, so $\langle D_sS(0,b),\gamma'(b)\rangle=\langle\mathrm{II}_ 2(V(b),V(b)),\gamma'(b)\rangle$; similarly at $a$ with $\mathrm{II}_ 1$. This is the formula. $\blacksquare$
