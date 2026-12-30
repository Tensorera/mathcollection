# GTM176 · Exercise 3.19

- **Statement:** [ch03-s06-other-homogeneous-riemannian-manifolds.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s06-other-homogeneous-riemannian-manifolds.tex)
- **Status:** Solved
- **Statement issue:** "$g$-invariant metric" should be "$G$-invariant metric"

The isotropy representation is $I_p(\varphi)=d\varphi_p:T_pM\to T_pM$ for $\varphi\in G_p$.

*The map is well defined:* if $g$ is $G$-invariant and $\varphi\in G_p$, then $g_p(d\varphi_pv,d\varphi_pw)=g_p(v,w)$, so $g_p$ is $I_p(G_p)$-invariant.

*Injective:* if $q=\varphi\cdot p$, then $g_q(v,w)=g_p(d\varphi_p^{-1}v,d\varphi_p^{-1}w)$, so $g$ is determined by $g_p$, since the action is transitive.

*Surjective:* let $\langle\cdot,\cdot\rangle$ be an $I_p(G_p)$-invariant inner product on $T_pM$. For $q=\varphi\cdot p$ define $g_q(v,w)=\langle d\varphi_p^{-1}v,d\varphi_p^{-1}w\rangle$. If also $q=\varphi'\cdot p$, then $\varphi'=\varphi\psi$ with $\psi\in G_p$ and $d\varphi'^{-1}_ p=d\psi_p^{-1}d\varphi_p^{-1}$, so by the invariance the definition does not depend on $\varphi$. *Invariance:* for $\theta\in G$ and $q=\varphi\cdot p$, $\theta\cdot q=(\theta\varphi)\cdot p$ and $g_{\theta q}(d\theta v,d\theta w)=\langle d(\theta\varphi)_ p^{-1}d\theta v,\dots\rangle=g_q(v,w)$. *Smoothness:* the orbit map $\pi:G\to M$, $\pi(\varphi)=\varphi\cdot p$, is a surjective smooth submersion, so near each point there is a smooth local section $\sigma$, $\sigma(q)\cdot p=q$. Then $g_q(v,w)=\langle d(\sigma(q)^{-1})_ qv,d(\sigma(q)^{-1})_ qw\rangle$, which depends smoothly on $q$ because the action $G\times M\to M$ is smooth. $\blacksquare$
