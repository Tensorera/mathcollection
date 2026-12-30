# GTM176 · Problem 9-3

- **Statement:** [ch09-s03-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch09-s03-ex01-problems.tex)
- **Status:** Solved

Let $\rho=\sqrt{R^2-h^2}$, the radius of $C_h$. Parametrize $C_h$ by arc length, $\gamma(s)=(\rho\cos\frac s\rho,\rho\sin\frac s\rho,h)$. $\gamma''=-\frac1{\rho^2}(x,y,0)$. The unit normal to $C_h$ tangent to the sphere and pointing into $\Omega$ (upwards) at $(x,y,h)$ is

```math
N=\frac1R\Big(-\frac{hx}\rho,-\frac{hy}\rho,\rho\Big)
```

(it is orthogonal to $(x,y,h)$ and to $\gamma'$ and has length $1$). So $\kappa_N=\langle D_s\gamma',N\rangle=\langle\gamma'',N\rangle=\frac{h\rho^2}{R\rho^3}=\frac h{R\rho}$.

*Gauss–Bonnet:* $\int_{C_h}\kappa_Nds=2\pi\rho\cdot\frac h{R\rho}=\frac{2\pi h}R$. The area of the cap is $\int_0^{2\pi}\int_h^RR\thinspace dz\thinspace d\theta=2\pi R(R-h)$, so $\int_\Omega K\thinspace dA=\frac{2\pi(R-h)}R$. The sum is $2\pi$. $\blacksquare$
