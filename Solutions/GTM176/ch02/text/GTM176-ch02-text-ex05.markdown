# GTM176 · Exercise 2.5

- **Statement:** [ch02-s02-riemannian-metrics.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s02-riemannian-metrics.tex)
- **Status:** Solved

Let $\lbrace (U_\alpha,\varphi_\alpha)\rbrace$ be an atlas of smooth charts (boundary charts included if $\partial M\ne\varnothing$), let $g_\alpha=\varphi_\alpha^\ast \overline g$ on $U_\alpha$, i.e. $g_\alpha=\sum_i(dx^i)^2$ in the chart, and let $\lbrace \psi_\alpha\rbrace$ be a smooth partition of unity subordinate to $\lbrace U_\alpha\rbrace$. Define $g=\sum_\alpha\psi_\alpha g_\alpha$, each term being extended by $0$ outside $\mathop{\mathrm{supp}}\psi_\alpha$. The sum is locally finite, so $g$ is a smooth symmetric covariant 2-tensor field. For $0\neq v\in T_pM$, $g(v,v)=\sum_\alpha\psi_\alpha(p)\thinspace g_\alpha(v,v)$: every term is $\ge0$, and since $\sum\psi_\alpha(p)=1$, there is an $\alpha$ with $\psi_\alpha(p)\gt 0$, for which $g_\alpha(v,v)\gt 0$. So $g$ is positive definite. $\blacksquare$
