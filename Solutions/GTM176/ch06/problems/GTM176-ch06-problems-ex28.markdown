# GTM176 · Problem 6-28

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

Write $H=\mathop{\mathrm{Iso}}(M)$. To show that $G$ acts properly it is enough to show: if $p_m\to p_0$ and $\varphi_m(p_m)\to q_0$, then a subsequence of $(\varphi_m)$ converges in $G$.

**(a)** $d(\varphi_m(p_0),\varphi_m(p_m))=d(p_0,p_m)\to0$ and $\varphi_m(p_m)\to q_0$, so $\varphi_m(p_0)\to q_0$.

**(b)** $(d\varphi_m(b_1),\dots,d\varphi_m(b_n))$ is an orthonormal basis of $T_{\varphi_m(p_0)}M$. The points $\varphi_m(p_0)$ lie in a compact set, and the bundle of orthonormal frames over a compact set is compact. So for a subsequence $d\varphi_{m_j}(b_i)\to c_i$, where $(c_i)$ is an orthonormal basis of $T_{q_0}M$. Let $A:T_{p_0}M\to T_{q_0}M$ be the linear isometry with $Ab_i=c_i$. By Proposition 5.20 and continuity of $\exp:TM\to M$ ($M$ is complete)

```math
\varphi_{m_j}(p_i)=\exp_{\varphi_{m_j}(p_0)}(\varepsilon\,d\varphi_{m_j}b_i)\to\exp_{q_0}(\varepsilon Ab_i).
```

**(c)** Let $x\in M$, $x=\exp_{p_0}(v)$, $v=v^ib_i$. Then $\varphi_{m_j}(x)=\exp_{\varphi_{m_j}(p_0)}(v^id\varphi_{m_j}b_i)\to\exp_{q_0}(Av)$. So $\varphi_{m_j}$ converges pointwise to a map $\varphi$, which is an isometry by Problem 6-8: $\varphi\in H$. That $\varphi\in G$ is shown at the end of (d).

**(d)** Define $F:H\to M^{n+1}$, $F(\psi)=(\psi(p_0),\dots,\psi(p_n))$. It is smooth, because $H$ acts smoothly.

*Injective:* if $F(\psi)=F(\psi')$, then $\psi$ and $\psi'$ agree at $p_0$ and at $p_i=\exp_{p_0}(\varepsilon b_i)$. $\psi'^{-1}\psi$ fixes $p_0$ and $p_i$, hence the unique minimizing geodesic between them, so its differential at $p_0$ fixes $b_i$ for all $i$. By Proposition 5.22 $\psi'^{-1}\psi=\mathrm{Id}$.

*The image is closed:* if $F(\psi_m)\to y$, then $\psi_m(p_0)\to y_0$, and by (b), (c) a subsequence of $\psi_m$ converges pointwise to some $\psi\in H$, so $y=F(\psi)$.

*$F$ is a homeomorphism onto $O=F(H)$:* $O$ is the orbit of $(p_0,\dots,p_n)$ under the action of $H$ on $M^{n+1}$. It is a closed subset of $M^{n+1}$, hence a locally compact Hausdorff space, for which the Baire theorem holds. $H$ is a Lie group, so it is a countable union of compact sets $K_i$. $O=\bigcup F(K_i)$ with $F(K_i)$ closed, so some $F(K_i)$ contains a nonempty open subset $V$ of $O$. $F|_ {K_i}$ is a continuous injective map of a compact space, so a homeomorphism onto $F(K_i)$. Since $F$ is injective, $F^{-1}(V)\subseteq K_i$, so $F^{-1}$ is continuous on $V$. For any $\psi_0\in H$, $F(\psi_0\psi)=\psi_0\cdot F(\psi)$, so $F^{-1}$ is continuous on each translate $\psi_0V$; these cover $O$. So $F^{-1}:O\to H$ is continuous.

Now $F(\varphi_{m_j})\to F(\varphi)$ by pointwise convergence, so $\varphi_{m_j}\to\varphi$ in $H$. $G$ is closed in $H$ and $\varphi_{m_j}\in G$, so $\varphi\in G$. So $G$ acts properly. $\blacksquare$
