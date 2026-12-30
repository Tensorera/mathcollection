# GTM128 · A.9

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved

$f(x)=h(x_1)h(x_2)+h(-x_1)h(-x_2)$. As $\frac d{dt}h(-t)=-\delta$, by Problem A.8

```math
\partial_1f=\delta(x_1)\bigl(h(x_2)-h(-x_2)\bigr)=\delta(x_1)\mathop{\mathrm{sgn}}(x_2),\qquad\partial_2f=\mathop{\mathrm{sgn}}(x_1)\,\delta(x_2),
```

that is, $\langle\partial_1f,\psi\rangle=\int_0^\infty\bigl(\psi(0,x_2)-\psi(0,-x_2)\bigr)dx_2$. And $\partial_1\partial_2f=\mathop{\mathrm{sgn}}'(x_1)\delta(x_2)=2\delta$. (Check: $f=\frac12(1+\mathop{\mathrm{sgn}}x_1\mathop{\mathrm{sgn}}x_2)$, whose mixed derivative is $\frac12\cdot2\delta(x_1)\cdot2\delta(x_2)$.) $\square$
