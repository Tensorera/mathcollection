# GTM176 · Problem 8-24

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

**(a)** The scalar curvature is invariant under isometries. If $M$ is homogeneous, any two points are related by an isometry, so $S$ is constant.

**(b)** By Problem 6-18 a 2-point homogeneous manifold is isotropic, and taking pairs $(p,p)$, $(q,q)$ it is homogeneous. By the first part of the solution of Problem 8-15 it is Einstein.

**(c)** Let $\Pi\subseteq T_pM$, $\Pi'\subseteq T_{p'}M$ be 2-planes. Let $\varepsilon\gt 0$ be so small that $B_{2\varepsilon}(p)$, $B_{2\varepsilon}(p')$ are geodesic balls and $\varepsilon$ is less than the convexity radii, so that $\exp_p(-\varepsilon v)$ and $\exp_p(\varepsilon v)$ are at the distance $2\varepsilon$ for unit $v\in T_pM$, and the same at $p'$. Let $(v',w')$ be an orthonormal basis of $\Pi'$ and $D=d(\exp_{p'}\varepsilon v',\exp_{p'}\varepsilon w')$. $0\lt D\lt 2\varepsilon$: $D=2\varepsilon$ would imply that the broken geodesic through $p'$ is minimizing, hence smooth, i.e. $w'=-v'$. Let $(v,u)$ be an orthonormal basis of $\Pi$ and $w_\alpha=\cos\alpha\thinspace v+\sin\alpha\thinspace u$. The function $\alpha\mapsto d(\exp_p\varepsilon v,\exp_p\varepsilon w_\alpha)$ is continuous on $[0,\pi]$, equal to $0$ at $0$ and $2\varepsilon$ at $\pi$. So for some $\alpha\in(0,\pi)$ it is $D$.

The triples $(p,\exp_p\varepsilon v,\exp_p\varepsilon w_\alpha)$ and $(p',\exp_{p'}\varepsilon v',\exp_{p'}\varepsilon w')$ have equal distances ($\varepsilon,\varepsilon,D$). By 3-point homogeneity there is an isometry $\varphi$ taking one to the other. As the minimizing geodesics from $p'$ to these points are unique, $d\varphi_p(v)=v'$, $d\varphi_p(w_\alpha)=w'$. So $d\varphi_p(\Pi)=\Pi'$, since $v,w_\alpha$ span $\Pi$. So $\sec(\Pi)=\sec(\Pi')$. $\blacksquare$
