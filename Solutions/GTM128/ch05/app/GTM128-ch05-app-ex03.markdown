# GTM128 · A.3

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved

**(i)** For $\psi\in C_0^\infty(\mathbb R)$, $\langle u',\psi\rangle=-\int_0^\infty\ln x\thinspace \psi'(x)dx$. On $]0,1[$ integrate by parts with the primitive $\psi(x)-\psi(0)$ of $\psi'$:

```math
-\int_\varepsilon^1\ln x\,\psi'dx=\ln\varepsilon\,(\psi(\varepsilon)-\psi(0))+\int_\varepsilon^1\frac{\psi(x)-\psi(0)}xdx\to\int_0^1\frac{\psi(x)-\psi(0)}xdx,
```

since $\ln1=0$ and $|\ln\varepsilon||\psi(\varepsilon)-\psi(0)|\le C\varepsilon|\ln\varepsilon|\to0$. On $]1,\infty[$, $-\int_1^\infty\ln x\thinspace \psi'dx=\int_1^\infty\frac{\psi(x)}xdx$. So

```math
\Bigl\langle\frac{du}{dx},\psi\Bigr\rangle=\int_0^1\frac{\psi(x)-\psi(0)}xdx+\int_1^\infty\frac{\psi(x)}xdx .
```

**(ii)** $\ln|x|=u(x)+u(-x)$. So for $\psi\in C_0^\infty$, integrating by parts on $|x|\gt \varepsilon$,

```math
\Bigl\langle\frac d{dx}\ln|x|,\psi\Bigr\rangle=-\lim_{\varepsilon\to0}\int_{|x|>\varepsilon}\ln|x|\,\psi'dx=\lim_{\varepsilon\to0}\Bigl(\ln\varepsilon\,(\psi(\varepsilon)-\psi(-\varepsilon))+\int_{|x|>\varepsilon}\frac{\psi(x)}xdx\Bigr)=\Bigl\langle\mathop{\mathrm{pv}}\frac1x,\psi\Bigr\rangle .
```

The derivative is the principal value $\mathop{\mathrm{pv}}\frac1x$. $\square$
