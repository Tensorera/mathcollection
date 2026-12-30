# GTM176 · Problem 6-30

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

Let $P:(0,\varepsilon)\times\mathbb S^{n-1}\to B_\varepsilon(p)\setminus\lbrace p\rbrace$, $P(r,\omega)=\exp_p(r\omega)$, with $\mathbb S^{n-1}$ the unit sphere in $T_pM$. $P$ is a diffeomorphism, and by the Gauss lemma $P^\ast g=dr^2+g_r$, where $g_r$ is a metric on $\mathbb S^{n-1}$ depending on $r$: the pullback of the induced metric on $\partial B_r(p)$ by $\omega\mapsto P(r,\omega)$. So the Riemannian density of $P^\ast g$ is $dr\thinspace \mu_{g_r}$, where $\mu_{g_r}$ is the density of $g_r$, and $\int_{\mathbb S^{n-1}}\mu_{g_r}=\mathop{\mathrm{Area}}(\partial B_r(p))$. A point has measure zero, so by Fubini's theorem

```math
\mathop{\mathrm{Vol}}(\overline B_\delta(p))=\int_0^\delta\Big(\int_{\mathbb S^{n-1}}\mu_{g_r}\Big)dr=\int_0^\delta\mathop{\mathrm{Area}}(\partial B_r(p))\,dr .\qquad\blacksquare
```
