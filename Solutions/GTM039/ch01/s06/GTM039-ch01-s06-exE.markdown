# GTM039 · 1.6.E

- **Statement:** [ch01-s06-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s06-ex01-exercises.tex)
- **Status:** Solved

Let $\tilde f$ be positive on $A_1$. By Proposition 1.6.2, $\tilde f$ is bounded, and $\Vert \tilde f\Vert =\tilde f(e)=M$. The restriction of $\tilde f$ to $A$ is $f$, and the norm of $A_1$ extends that of $A$. So $f$ is bounded and $\Vert f\Vert \le\Vert \tilde f\Vert =M$.

*Remark (sufficiency).* The conditions are also sufficient. Let $f$ be positive and bounded, $M\ge\Vert f\Vert$, and let $(e_\alpha)$ be an approximate unit of $A$. By (1.6.1), $|f(xe_\alpha)|^2\le f(xx^\ast )f(e_\alpha^2)\le\Vert f\Vert f(xx^\ast )$, so $|f(x)|^2\le\Vert f\Vert f(xx^\ast )$, and in the same way $|f(x)|^2\le\Vert f\Vert f(x^\ast x)$. So

```math
\tilde f\bigl((\lambda e+x)^*(\lambda e+x)\bigr)=|\lambda|^2M+2\mathop{\mathrm{Re}}\bar\lambda f(x)+f(x^*x)\ge|\lambda|^2M-2|\lambda|\sqrt{Mf(x^*x)}+f(x^*x)\ge0 .
```

(Here $f(x^\ast )=\overline{f(x)}$ holds, by continuity from $f(x^\ast e_\alpha)=\overline{f(e_\alpha x)}$.) $\blacksquare$
