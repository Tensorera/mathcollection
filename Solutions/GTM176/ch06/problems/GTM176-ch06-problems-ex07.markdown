# GTM176 · Problem 6-7

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** in (a) the limit is for $t\searrow0$

**(a)** Let $B$ be a geodesically convex geodesic ball around $p$ with normal coordinates, $g_{ij}(x)=\delta_{ij}+O(|x|^2)$ (the first derivatives vanish at $p$). Let $C_0$ be such that $(1-C_0|x|^2)|\xi|\le|\xi|_ g\le(1+C_0|x|^2)|\xi|$ for $x$ in a smaller ball, $|\cdot|$ the Euclidean norm. Let $x_t=tv$, $y_t=tw$ be the coordinates of $\exp_ptv$, $\exp_ptw$. The coordinate segment from $x_t$ to $y_t$ is in $|x|\le ct$, $c=\max(|v|,|w|)$, so $d_g\le(1+C_0c^2t^2)t|v-w|$. A minimizing geodesic from $x_t$ to $y_t$ lies in the ball $|x|\le c't$ with $c'=2c$: its points have distance at most $ct+\frac12\cdot2ct$ from $p$. So its $g$-length is at least $(1-4C_0c^2t^2)$ times its Euclidean length, which is $\ge t|v-w|$. Dividing by $t$ and letting $t\searrow0$ we get the claim.

**(b)** Let $\gamma:I\to M$ be a unit-speed geodesic and $t_0\in I$. As geodesics are locally minimizing, $d_g(\gamma(s),\gamma(t))=|s-t|$ for $s,t$ near $t_0$. So $c=\varphi\circ\gamma$ satisfies $d_{\widetilde g}(c(s),c(t))=|s-t|$ near $t_0$. Let $s_1\lt t\lt s_2$ be close to $t_0$, and join $c(s_1)$ to $c(t)$ and $c(t)$ to $c(s_2)$ by minimizing geodesic segments (possible near $c(t_0)$, in a uniformly normal neighborhood). The length of the broken curve is $(t-s_1)+(s_2-t)=d_{\widetilde g}(c(s_1),c(s_2))$, so it is minimizing, hence a geodesic when parametrized by arc length (Theorem 6.4). In a uniformly normal neighborhood the minimizing geodesic from $c(s_1)$ to $c(s_2)$ is unique; call it $\sigma:[s_1,s_2]\to\widetilde M$ (unit speed). So $c(t)=\sigma(t)$, the point of $\sigma$ at the distance $t-s_1$, for all $t\in(s_1,s_2)$. So $c$ is a geodesic near $t_0$.

**(c)** Choose $\varepsilon'$ so that $B_{\varepsilon'}(\varphi(p))$ is a geodesic ball and $\varepsilon\le\varepsilon'$ so that $B_\varepsilon(p)$ is a geodesic ball. $\varphi$ takes the metric ball $B_\varepsilon(p)$ into $B_{\varepsilon'}(\varphi(p))$. Put $\psi=(\exp_{\varphi(p)}|_ {B_{\varepsilon'}(0)})^{-1}\circ\varphi\circ\exp_p$ on $B_\varepsilon(0)\subseteq T_pM$. It is continuous, and $\psi(0)=0$.

**(d)** For $v\in B_\varepsilon(0)$, $t\mapsto\varphi(\exp_ptv)$, $0\le t\le1$, is a geodesic by (b), starting at $\varphi(p)$ and lying in the geodesic ball, so it is $\exp_{\varphi(p)}(tu)$ for some $u$, and $u=\psi(v)$ (take $t=1$). So $\psi(tv)=t\psi(v)$. By (a), applied in $\widetilde M$ and in $M$,

```math
|\psi(v)-\psi(w)|_{\widetilde g}=\lim_{t\searrow0}\frac{d_{\widetilde g}(\exp t\psi(v),\exp t\psi(w))}t=\lim_{t\searrow0}\frac{d_{\widetilde g}(\varphi(\exp_ptv),\varphi(\exp_ptw))}t=\lim_{t\searrow0}\frac{d_g(\exp_ptv,\exp_ptw)}t=|v-w|_g .
```

Extend $\psi$ to $T_pM$ by $\psi(v)=s\psi(v/s)$ for large $s$; this is consistent by homogeneity, and the extended map preserves all distances and $0$. The computation in Problem 2-2 shows that $\psi$ preserves inner products, so $\dim M\le\dim\widetilde M$, and applying the same to $\varphi^{-1}$ the dimensions are equal. By Problem 2-2 $\psi$ is a linear isometry.

**(e)** On $B_\varepsilon(p)$, $\varphi=\exp_{\varphi(p)}\circ\psi\circ(\exp_p)^{-1}$ is a composition of smooth maps, and $d\varphi_p=\psi$, as $d(\exp)_ 0=\mathrm{Id}$.

**(f)** So $\varphi$ is smooth, and $d\varphi_p$ is a linear isometry at every $p$. $\varphi$ is bijective, so it is a diffeomorphism with $\varphi^\ast \widetilde g=g$: a Riemannian isometry. $\blacksquare$
