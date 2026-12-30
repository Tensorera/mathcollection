# GTM176 · Problem 2-23

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**(a)** Apply Problem 2-22(b) with $X=\mathop{\mathrm{grad}}v$: $\mathop{\mathrm{div}}X=\Delta v$ and $\langle\mathop{\mathrm{grad}}v,N\rangle=Nv$. This gives the first identity. Interchange $u$ and $v$ and subtract: the terms $\int\langle\mathop{\mathrm{grad}}u,\mathop{\mathrm{grad}}v\rangle$ cancel, and we get the second.

**(b)** Let $w=u-v$. It is harmonic and $w=0$ on $\partial M$. The first identity with $u=v=w$: $0=\int_Mw\Delta w=\int_{\partial M}wNw-\int_M|\mathop{\mathrm{grad}}w|^2=-\int_M|\mathop{\mathrm{grad}}w|^2$. So $\mathop{\mathrm{grad}}w\equiv0$, $w$ is constant on the connected $M$, and $w=0$ on $\partial M\neq\varnothing$. So $w\equiv0$.

**(c)** If $\partial M=\varnothing$ and $\Delta u=0$, the same computation gives $\int|\mathop{\mathrm{grad}}u|^2=0$, so $u$ is constant; constants are harmonic. For any smooth $u$ the first identity with the pair $(1,u)$ gives $\int_M\Delta u\thinspace dV_g=-\int_M\langle\mathop{\mathrm{grad}}1,\mathop{\mathrm{grad}}u\rangle dV_g=0$. $\blacksquare$
