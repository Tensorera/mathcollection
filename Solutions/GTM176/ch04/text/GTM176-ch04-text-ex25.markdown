# GTM176 · Exercise 4.25

- **Statement:** [ch04-s08-covariant-derivatives-along-curves.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s08-covariant-derivatives-along-curves.tex)
- **Status:** Solved

In coordinates $D_tV(t)=\big(\dot V^k(t)+\dot\gamma^i(t)V^j(t)\Gamma_{ij}^k(\gamma(t))\big)\partial_k|_ {\gamma(t)}$.

**(i)** The expression is $\mathbb R$-linear in $(V^k)$.

**(ii)** $D_t(fV)=\big(\dot fV^k+f\dot V^k+\dot\gamma^ifV^j\Gamma^k_{ij}\big)\partial_k=\dot fV+fD_tV$.

**(iii)** Let $V$ be extendible, $V(t)=\widetilde V_{\gamma(t)}$, $\widetilde V=\widetilde V^k\partial_k$ near $\gamma(t_0)$. Then $V^k(t)=\widetilde V^k(\gamma(t))$ and $\dot V^k=\dot\gamma^i\partial_i\widetilde V^k=\gamma'(t)\widetilde V^k$. So

```math
D_tV(t)=\big(\gamma'(t)\widetilde V^k+\dot\gamma^i(t)\widetilde V^j(\gamma(t))\Gamma_{ij}^k(\gamma(t))\big)\partial_k=\nabla_{\gamma'(t)}\widetilde V .\qquad\blacksquare
```
