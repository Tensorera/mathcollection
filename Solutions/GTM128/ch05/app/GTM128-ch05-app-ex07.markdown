# GTM128 · A.7

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved

Take $\int j=1$, $\mathop{\mathrm{supp}}j\subset[-1,1]$. $f$ is bounded, so $g_\varepsilon=j_\varepsilon\ast f\in C^\infty(\mathbb R)$, $|g_\varepsilon|\le\Vert j\Vert _{L^1}$.

- **$x\le-\varepsilon$:** $g_\varepsilon=0$.
- **$x$ fixed, $x\gt 0$:** $f$ is smooth near $x$, so $g_\varepsilon(x)\to\sin\frac1x$, uniformly for $x\ge a\gt 0$ with all derivatives.
- **Near $0$:** at the point $x$ the function $\sin\frac1x$ oscillates with the local wavelength $2\pi x^2$. Convolution with $j_\varepsilon$ averages over a length $\varepsilon$. So for $x\gg\sqrt\varepsilon$ the oscillations are resolved and $g_\varepsilon\approx\sin\frac1x$, and for $x\ll\sqrt\varepsilon$ they are averaged out and $g_\varepsilon\approx0$.

*Proof of the last statement.* Since $\sin\frac1y=y^2\frac d{dy}\cos\frac1y$, integration by parts gives

```math
g_\varepsilon(x)=\int_0^\infty\sin\tfrac1y\,j_\varepsilon(x-y)dy=-\int_0^\infty\cos\tfrac1y\,\frac d{dy}\bigl(y^2j_\varepsilon(x-y)\bigr)dy .
```

On the support $0\leq y\le|x|+\varepsilon$, so $|g_\varepsilon(x)|\le C\bigl((|x|+\varepsilon)+\frac{(|x|+\varepsilon)^2}\varepsilon\bigr)$. For $|x|\le\eta\sqrt\varepsilon$ this is at most $C'(\eta^2+\sqrt\varepsilon)$, which is small.

*Sketch.* $g_\varepsilon$ is $0$ on the left, stays almost flat near $0$, begins to oscillate with small amplitude at $x$ of order $\sqrt\varepsilon$, reaches amplitude $1$ there, and then follows $\sin\frac1x$, with its last zero at $x=\frac1\pi$ and the final decay like $\frac1x$. As $\varepsilon\to0$ the flat part shrinks, and more and more oscillations appear.

```text
                    /\  /\    __
  ________________/\  \/  \  /   \___ ___ ...        eps > 0
        0     ~ sqrt(eps)  \/
```

$g_\varepsilon\to f$ pointwise for $x\neq0$ and, as $g_\varepsilon(0)\to0=f(0)$, also at $0$; in $L^p_{\rm loc}$ for $p\lt \infty$; but not uniformly near $0$, since $f$ is not continuous there.
