# GTM176 · Problem 6-24

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

**(a)** Let $\gamma$ be a geodesic. $\frac d{dt}\langle X,\gamma'\rangle=\langle\nabla_{\gamma'}X,\gamma'\rangle=0$, because $(\nabla X)^\flat$ is antisymmetric (Problem 5-22). So $\langle X,\gamma'\rangle$ is constant along $\gamma$; if it is zero at one point, it is zero everywhere.

**(b)** Let $X_p=0$ and let $S$ be the geodesic sphere of radius $r$ around $p$, $q\in S$ the endpoint of the radial geodesic $\gamma$. $X$ vanishes at $p$, so it is orthogonal to $\gamma'$ at $p$, and by (a) $X_q\perp\gamma'(r)$. By the Gauss lemma $\gamma'(r)^\perp=T_qS$. So $X$ is tangent to $S$.

**(c)** Let $\dim M=n$ be odd, $X_p=0$. The endomorphism $A:v\mapsto\nabla_vX$ of $T_pM$ is skew-adjoint, and $\det A=\det A^\ast =\det(-A)=-\det A$, so $\det A=0$ and there is a unit vector $v$ with $\nabla_vX=0$. Let $\theta_t$ be the flow of $X$ near $p$; $\theta_t(p)=p$, and the maps $\theta_t$ are isometries between neighborhoods of $p$. *$d(\theta_t)_ p=e^{tA}$:* $B_t=d(\theta_t)_ p$ is a one-parameter group, and in coordinates with center $p$ $\frac d{dt}|_ 0B_t$ is the matrix $\partial_jX^i(p)$, which is $A$ since $X_p=0$. So $d(\theta_t)_ pv=v$. By naturality of the exponential map $\theta_t(\exp_p(sv))=\exp_p(sv)$ for small $s$ and $t$. So $X=0$ at the points $\exp_p(sv)$, and $p$ is not an isolated zero. $\blacksquare$
