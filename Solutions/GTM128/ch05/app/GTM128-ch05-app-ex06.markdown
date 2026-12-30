# GTM128 · A.6

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved

Let $\mathop{\mathrm{supp}}j\subset\lbrace |x|\le R\rbrace$ and $I=\int j\gt 0$ (usually $I=1$). $\mu$ is given by the characteristic function of the ball, so

```math
(j_\varepsilon*\mu)(x)=\int_{|y|\le1}j_\varepsilon(x-y)dy=\int_{|x-\varepsilon z|\le1}j(z)dz .
```

This is a $C^\infty$ function with $0\le j_\varepsilon\ast \mu\le I$, equal to $I$ for $|x|\le1-\varepsilon R$ and to $0$ for $|x|\ge1+\varepsilon R$. In the shell $\bigl||x|-1\bigr|\lt \varepsilon R$ it passes smoothly from $I$ to $0$, and its gradient has size about $\frac1\varepsilon$.

```text
      I  ______________________
        /                      \        width of the transition: about 2*eps*R
  _____/                        \_____
      -1                         1      (section along a line through 0)
```

As $\varepsilon\to0$ the two edges become steeper, and the functions converge to $I\chi_{|x|\lt 1}$ pointwise for $|x|\ne1$, in every $L^p$, $p\lt \infty$, and in $\mathcal D'$. They do not converge uniformly. On $|x|=1$ the limit is $\int_{x\cdot z\gt 0}j(z)dz$, which is $\frac I2$ for even $j$.
