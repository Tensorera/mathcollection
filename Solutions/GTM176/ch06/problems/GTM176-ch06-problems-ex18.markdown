# GTM176 · Problem 6-18

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

**2-point homogeneous $\Rightarrow$ isotropic.** Let $v,w\in T_pM$ be unit vectors and let $\varepsilon$ be smaller than the injectivity radius at $p$. The points $q=\exp_p\varepsilon v$, $q'=\exp_p\varepsilon w$ satisfy $d(p,q)=\varepsilon=d(p,q')$. So there is an isometry $\varphi$ with $\varphi(p)=p$, $\varphi(q)=q'$. It takes the unique minimizing geodesic from $p$ to $q$ to that from $p$ to $q'$, so $d\varphi_p(v)=w$.

**Isotropic $\Rightarrow$ 2-point homogeneous.** *Homogeneous.* Let $p\in M$ and let $U$ be a geodesic ball around $p$ and $q\in U$, $q\neq p$, $\gamma:[0,l]\to M$ the unit-speed minimizing geodesic from $p$ to $q$ and $m=\gamma(l/2)$. $M$ is isotropic at $m$, so there is an isometry $\varphi$ fixing $m$ with $d\varphi_m(\gamma'(l/2))=-\gamma'(l/2)$. Then $\varphi(\gamma(l/2+t))=\gamma(l/2-t)$, so $\varphi(p)=q$. So the orbit of each point under $\mathop{\mathrm{Iso}}(M)$ contains a neighborhood of the point; since orbits are homogeneous, each orbit is open. The orbits are disjoint and $M$ is connected, so there is one orbit.

By Problem 6-12(c) $M$ is complete.

*Two points.* Let $d(p_1,p_2)=d(q_1,q_2)=l$. Choose an isometry $\varphi$ with $\varphi(p_1)=q_1$. If $l=0$ we are done. Let $\gamma,\sigma$ be unit-speed minimizing geodesics from $q_1$ to $\varphi(p_2)$ and from $q_1$ to $q_2$, both of length $l$. By isotropy there is an isometry $\psi$ fixing $q_1$ with $d\psi(\gamma'(0))=\sigma'(0)$. Then $\psi(\varphi(p_2))=\psi(\gamma(l))=\sigma(l)=q_2$ and $\psi(\varphi(p_1))=q_1$. $\blacksquare$
