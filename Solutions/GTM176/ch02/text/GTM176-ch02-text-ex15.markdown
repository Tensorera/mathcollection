# GTM176 · Exercise 2.15

- **Statement:** [ch02-s08-riemannian-submanifolds.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s08-riemannian-submanifolds.tex)
- **Status:** Solved

Let $\dim\widetilde M=m$, $\dim M=n$. By Proposition A.22 there are slice coordinates $(x^1,\dots,x^m)$ on a neighborhood $\widetilde U$ of $p$: $M\cap\widetilde U$ is the set where $x^{n+1}=\dots=x^m=0$ (and additionally $x^n\ge0$, if $M$ has boundary and $p\in\partial M$). At points of $M\cap\widetilde U$ the vectors $\partial_1,\dots,\partial_n$ span $TM$.

Apply Proposition 2.8 to the frame $(\partial_1,\dots,\partial_m)$ on $\widetilde U$: there is a smooth orthonormal frame $(E_1,\dots,E_m)$ on $\widetilde U$ with $\mathop{\mathrm{span}}(E_1,\dots,E_k)=\mathop{\mathrm{span}}(\partial_1,\dots,\partial_k)$ at each point for each $k$. With $k=n$: at points of $M\cap\widetilde U$ the vectors $E_1,\dots,E_n$ span $T_qM$. So the frame is adapted to $M$. $\blacksquare$
