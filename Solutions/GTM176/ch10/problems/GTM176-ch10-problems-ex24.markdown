# GTM176 · Problem 10-24

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** $M$ connected; the radius may be $\infty$

Let $\rho\in(0,\infty]$ be the supremum of the $r$ such that $\exp_p$ is injective on $B_r(0)\subseteq T_pM$; then $\exp_p$ is injective on $B_\rho(0)$, the largest such ball. On $B_{\mathop{\mathrm{inj}}(p)}(0)$ $\exp_p$ is a diffeomorphism onto its image, so $\mathop{\mathrm{inj}}(p)\le\rho$.

Suppose $b=\mathop{\mathrm{inj}}(p)\lt \infty$, and let $r\gt b$. By Proposition 10.36 the cut locus of $p$ is not empty and has distance $b$ from $p$. So there is a unit vector $v$ with $t_{\rm cut}(p,v)\lt r$. Choose $b'$ with $t_{\rm cut}(p,v)\lt b'\lt r$. By definition of the cut time $\gamma_v|_ {[0,b']}$ is not minimizing. $M$ is complete, so there is a minimizing geodesic from $p$ to $\gamma_v(b')$, i.e. $w\in T_pM$ with $\exp_pw=\exp_p(b'v)$ and $|w|\lt b'$. So $w\neq b'v$ are two points of $B_r(0)$ with the same image, and $\exp_p$ is not injective on $B_r(0)$. Hence $\rho\le b$. $\blacksquare$
