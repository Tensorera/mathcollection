# GTM128 · A.5

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved

$\langle\mu,\psi\rangle=\int_{|x|\le1}\psi\thinspace dx$. Let $\sigma$ be the surface measure on $S=\lbrace |x|=1\rbrace$, with the outward normal $n=x$.

**(i)** $\bigl\langle\frac{\partial\mu}{\partial x_i},\psi\bigr\rangle=-\int_{|x|\le1}\partial_i\psi\thinspace dx=-\int_Sx_i\psi\thinspace d\sigma$. So $\frac{\partial\mu}{\partial x_i}=-x_i\thinspace \sigma$.

**(ii)** $\langle\Delta\mu,\psi\rangle=\int_{|x|\le1}\Delta\psi\thinspace dx=\int_S\frac{\partial\psi}{\partial r}d\sigma$: the integral of the outward normal derivative over the unit sphere (a "double layer"). $\square$

(For $d=1$, $S=\lbrace \pm1\rbrace$: $\mu'=\delta(x+1)-\delta(x-1)$, $\mu''=\delta'(x+1)-\delta'(x-1)$.)
