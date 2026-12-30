# GTM176 · Problem 6-5

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

$W$ is a uniformly normal neighborhood of $p$: there is $\delta\gt 0$ such that for every $q\in W$, $W$ is contained in the geodesic ball of radius $\delta$ around $q$.

**(a)** For $(q,v,t)\in W_\varepsilon$ we have $q\in B_\varepsilon(p)$, $|t|\lt 2\varepsilon$. *$\exp_q(tv)$ is defined and in $B_{3\varepsilon}(p)$:* $B_{3\varepsilon}(p)\subseteq W\subseteq B_\delta(q)$. The ball $B_{3\varepsilon}(p)$ is a geodesic ball, because it is contained in the geodesic ball $B_\delta(p)$. We have $2\varepsilon\le\delta$: if $M$ is not a point, take a unit-speed radial geodesic from $p$; its points at distances up to $3\varepsilon$ belong to $W\subseteq B_\delta(p)$, so $3\varepsilon\le\delta$. So $\exp_q(tv)$ is defined for $|t|\lt 2\varepsilon$, and $d_g(p,\exp_q(tv))\lt \varepsilon+2\varepsilon$. In normal coordinates centered at $p$ on $B_{3\varepsilon}(p)$, $d_g(p,x)^2=\sum(x^i)^2$, a smooth function, and $(q,v,t)\mapsto\exp_q(tv)$ is smooth. So $f$ is smooth.

**(b)** Fix $\varepsilon_1$ as in (a). $f(p,v,t)=t^2$ for unit $v\in T_pM$. So $\partial^2f/\partial t^2=2$ on the set $K=\lbrace (p,v,0):v\in T_pM,|v|=1\rbrace$, which is compact. The set where $\partial^2f/\partial t^2\gt 0$ is open in $W_{\varepsilon_1}$ and contains $K$. By compactness of the unit sphere there is $\varepsilon\lt \varepsilon_1$ such that it contains all $(q,v,t)$ with $q\in B_\varepsilon(p)$, $|v|=1$, $|t|\lt 2\varepsilon$. (In a local trivialization of the unit tangent bundle by an orthonormal frame, $K$ is $\lbrace p\rbrace \times\mathbb S^{n-1}\times\lbrace 0\rbrace$, and the tube lemma applies.) So $\partial^2f/\partial t^2\gt 0$ on $W_\varepsilon$, and the same is true for all smaller $\varepsilon$.

**(c)** Let $q_1,q_2\in B_\varepsilon(p)$ and let $\gamma:[0,l]\to M$ be a minimizing unit-speed geodesic from $q_1$ to $q_2$, $l=d_g(q_1,q_2)\lt 2\varepsilon$. $\gamma(t)=\exp_{q_1}(tv)$ with $v=\gamma'(0)$, so $d_g(p,\gamma(t))^2=f(q_1,v,t)$, a function with positive second derivative on $[0,l]$. A convex function on an interval attains its maximum at an endpoint.

**(d)** Let $q_1\ne q_2$ be in $B_\varepsilon(p)$. $q_2\in W\subseteq B_\delta(q_1)$, a geodesic ball around $q_1$. So there is exactly one minimizing geodesic segment in $M$ from $q_1$ to $q_2$, the radial one. By (c) for all $t$, $d_g(p,\gamma(t))\le\max(d_g(p,q_1),d_g(p,q_2))\lt \varepsilon$. So $\gamma$ lies in $B_\varepsilon(p)$, and $B_\varepsilon(p)$ is geodesically convex. This holds for all sufficiently small $\varepsilon$, which is Theorem 6.17. $\blacksquare$
