# GTM176 · Problem 4-13

- **Statement:** [ch04-s11-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s11-ex01-problems.tex)
- **Status:** Solved

$\nabla=\varphi^\ast \widetilde\nabla$ means $d\varphi(\nabla_XY)=\widetilde\nabla_{\varphi_\ast X}(\varphi_\ast Y)$.

**(a)** Define an operator on vector fields along $\gamma$ by $\widehat D_tV=d\varphi^{-1}\big(\widetilde D_t(d\varphi\circ V)\big)$. We check that it has the properties characterizing $D_t$ in Theorem 4.24. It is $\mathbb R$-linear. $\widehat D_t(fV)=d\varphi^{-1}(\dot f\thinspace d\varphi\circ V+f\widetilde D_t(d\varphi\circ V))=\dot fV+f\widehat D_tV$. If $V(t)=\widetilde V_{\gamma(t)}$ is extendible, then $d\varphi\circ V$ is extendible by $\varphi_\ast \widetilde V$, and $\widetilde D_t(d\varphi\circ V)=\widetilde\nabla_{(\varphi\circ\gamma)'}(\varphi_\ast \widetilde V)=\widetilde\nabla_{d\varphi(\gamma')}(\varphi_\ast \widetilde V)=d\varphi(\nabla_{\gamma'}\widetilde V)$, so $\widehat D_tV=\nabla_{\gamma'(t)}\widetilde V$. By uniqueness $\widehat D_t=D_t$, which is (a).

**(b)** If $\gamma$ is a $\nabla$-geodesic, by (a) with $V=\gamma'$: $\widetilde D_t(\varphi\circ\gamma)'=\widetilde D_t(d\varphi\circ\gamma')=d\varphi(D_t\gamma')=0$.

**(c)** Let $v\in T_{\gamma(t_0)}M$ and let $V$ be the parallel field along $\gamma$ with $V(t_0)=v$. By (a) $d\varphi\circ V$ is parallel along $\varphi\circ\gamma$, with value $d\varphi(v)$ at $t_0$. So $P^{\varphi\circ\gamma}_ {t_0t_1}(d\varphi v)=d\varphi(V(t_1))=d\varphi(P^\gamma_{t_0t_1}v)$. $\blacksquare$
