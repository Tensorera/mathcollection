# GTM128 · A.8

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved

$f(x)=h(x_1)h(x_2)$ with the Heaviside function $h$.

**(i)** $\langle\partial_1f,\psi\rangle=-\int_0^\infty\int_0^\infty\partial_1\psi\thinspace dx_1dx_2=\int_0^\infty\psi(0,x_2)dx_2$. So $\partial_1f=\delta(x_1)h(x_2)$, the integral over the positive $x_2$-axis. In the same way $\partial_2f=h(x_1)\delta(x_2)$: $\langle\partial_2f,\psi\rangle=\int_0^\infty\psi(x_1,0)dx_1$.

**(ii)** $\langle\partial_1\partial_2f,\psi\rangle=\int_0^\infty\int_0^\infty\partial_1\partial_2\psi\thinspace dx_1dx_2=\psi(0,0)$. So $\partial_1\partial_2f=\delta$. $\square$
