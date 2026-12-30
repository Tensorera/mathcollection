# GTM128 · A.10

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved

In polar coordinates $f=\frac12\sin2\theta$. For $x\ne0$ elementary calculus gives

```math
g_1:=\partial_1f=\frac{x_2(x_2^2-x_1^2)}{r^4},\qquad g_2:=\partial_2f=\frac{x_1(x_1^2-x_2^2)}{r^4},\qquad G:=\partial_1\partial_2f=\frac{-x_1^4+6x_1^2x_2^2-x_2^4}{r^6}=-\frac{\cos4\theta}{r^2} .
```

**(i)** $g_1$, $g_2$ are homogeneous of degree $-1$, so they are locally integrable in $\mathbb R^2$. Integrate by parts on $r\gt \varepsilon$: the boundary term is bounded by $2\pi\varepsilon\cdot\sup|f|\sup|\psi|\to0$. So the distribution derivatives are $\partial_if=g_i$, without any contribution at $0$.

**(ii)** $\langle\partial_1\partial_2f,\psi\rangle=\langle\partial_1g_2,\psi\rangle=-\lim_{\varepsilon\to0}\int_{r\gt \varepsilon}g_2\thinspace \partial_1\psi\thinspace dx$. The outward normal of $\lbrace r\gt \varepsilon\rbrace$ on $r=\varepsilon$ is $-\frac xr$, so

```math
-\int_{r>\varepsilon}g_2\,\partial_1\psi\,dx=\int_{r>\varepsilon}G\psi\,dx+\int_{r=\varepsilon}\frac{x_1}rg_2\,\psi\,d\sigma .
```

On $r=\varepsilon$, $\frac{x_1}rg_2=\frac1\varepsilon\cos^2\theta\cos2\theta$. So the last term tends to $\psi(0)\int_0^{2\pi}\cos^2\theta\cos2\theta\thinspace d\theta=\psi(0)\int_0^{2\pi}\frac{1+\cos2\theta}2\cos2\theta\thinspace d\theta=\frac\pi2\psi(0)$. The first term has a limit, because $\int_0^{2\pi}\cos4\theta\thinspace d\theta=0$: it equals $\int_{\varepsilon\lt r\lt 1}G(\psi-\psi(0))dx+\int_{r\gt 1}G\psi\thinspace dx$, and $|G(\psi-\psi(0))|\le\frac Cr$. So

```math
\partial_1\partial_2f=\mathop{\mathrm{pv}}\Bigl(-\frac{\cos4\theta}{r^2}\Bigr)+\frac\pi2\,\delta,\qquad\Bigl\langle\mathop{\mathrm{pv}}G,\psi\Bigr\rangle=\lim_{\varepsilon\to0}\int_{r>\varepsilon}G\psi\,dx .
```

(By symmetry $\partial_2g_1$ gives the same result: $\int\sin\theta\cdot\sin\theta(\sin^2\theta-\cos^2\theta)d\theta=\frac\pi2$.) $\square$
