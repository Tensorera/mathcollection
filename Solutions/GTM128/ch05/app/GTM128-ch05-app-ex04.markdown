# GTM128 · A.4

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved

We use: $xT=0\iff T=C\delta$ (Problem 2.4.2), $T'=0\iff T=C$, $x\delta'=-\delta$, $x\delta''=-2\delta'$, $x^2\delta''=2\delta$. $h$ is the Heaviside function and $C,C_1,C_2$ are arbitrary constants.

**(i)** $T=C\delta$.

**(ii)** $T'=C_1\delta$, so $T=C_1h+C_2$.

**(iii)** $x^2(\frac12\delta'')=\delta$. For the homogeneous equation $x(xT)=0$: $xT=C\delta$, and $x(-C\delta')=C\delta$, so $T=-C\delta'+C_2\delta$. General solution: $T=\frac12\delta''+C_1\delta'+C_2\delta$.

**(iv)** $xT'=\delta=x(-\delta')$, so $T'=-\delta'+C_1\delta$ and $T=-\delta+C_1h+C_2$.

**(v)** $T=h+C$.

**(vi)** $(e^xT)'=e^x(T'+T)=e^x\delta=\delta$, so $e^xT=h+C$ and $T=e^{-x}h(x)+Ce^{-x}$.

**(vii)** $T_0=\frac12e^{-|x|}$: $T_0'=-\frac12\mathop{\mathrm{sgn}}(x)e^{-|x|}$, $T_0''=\frac12e^{-|x|}-\delta$, so $T_0-T_0''=\delta$. The solutions of the homogeneous equation are the classical ones. $T=\frac12e^{-|x|}+C_1e^x+C_2e^{-x}$. $\square$
