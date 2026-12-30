# GTM176 · Problem 6-23

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

**(a)** Let $\Gamma$ be a proper variation of the admissible curve $\gamma$, $V$ its variation field, smooth on the intervals $[a_{i-1},a_i]$. As in Theorem 6.3, with $S=\partial_s\Gamma$, $T=\partial_t\Gamma$,

```math
\frac{d}{ds}E(\Gamma_s)=\sum_i\int_{a_{i-1}}^{a_i}\langle D_sT,T\rangle dt=\sum_i\int_{a_{i-1}}^{a_i}\langle D_tS,T\rangle dt=\sum_i\Big(\langle S,T\rangle\Big|_{a_{i-1}}^{a_i}-\int_{a_{i-1}}^{a_i}\langle S,D_tT\rangle dt\Big).
```

At $s=0$, $V(a)=V(b)=0$:

```math
\frac d{ds}\Big|_0E(\Gamma_s)=-\int_a^b\langle V,D_t\gamma'\rangle dt-\sum_{i=1}^{k-1}\langle V(a_i),\Delta_i\gamma'\rangle .
```

If $\gamma$ is a geodesic, this vanishes for all $V$. Conversely suppose it vanishes for every proper variation; every proper piecewise smooth $V$ is a variation field. Taking $V=\varphi D_t\gamma'$ with a bump function $\varphi$ supported in $(a_{i-1},a_i)$ we get $D_t\gamma'=0$ on each subinterval; then taking $V$ with $V(a_i)=\Delta_i\gamma'$, zero at the other $a_j$, $\Delta_i\gamma'=0$. So $\gamma$ is $C^1$ and by uniqueness of geodesics it is a geodesic on $[a,b]$.

**(b)** By the Cauchy–Schwarz inequality, for every admissible $\sigma:[a,b]\to M$

```math
L(\sigma)^2=\Big(\int_a^b|\sigma'|dt\Big)^2\le(b-a)\int_a^b|\sigma'|^2dt=2(b-a)E(\sigma),\qquad(*)
```

with equality if and only if $|\sigma'|$ is constant. Let $\gamma$ minimize energy, and let $\sigma$ be an admissible curve with the same endpoints; let $\widetilde\sigma:[a,b]\to M$ be its constant-speed reparametrization. Then $L(\gamma)^2\le2(b-a)E(\gamma)\le2(b-a)E(\widetilde\sigma)=L(\widetilde\sigma)^2=L(\sigma)^2$.

**(c)** Let $\gamma$ minimize length. If it has constant speed, then for every admissible $\sigma$ with the same endpoints, $2(b-a)E(\gamma)=L(\gamma)^2\le L(\sigma)^2\le2(b-a)E(\sigma)$, so $\gamma$ minimizes energy. If its speed is not constant, let $\widetilde\gamma$ be the constant-speed reparametrization: $2(b-a)E(\widetilde\gamma)=L(\gamma)^2\lt 2(b-a)E(\gamma)$, so $\gamma$ does not minimize energy. $\blacksquare$
