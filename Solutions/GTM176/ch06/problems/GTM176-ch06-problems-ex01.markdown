# GTM176 · Problem 6-1

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

Let $\gamma:I\to M$ be a maximal unit-speed geodesic; $I$ is an open interval.

**(a)** $\gamma$ is a local diffeomorphism (dimension 1, $\gamma'\neq0$), so its image is open. *Closed:* let $q$ be a limit point of $\gamma(I)$ and let $B$ be a geodesic ball around $q$ of radius $\varepsilon$; it is the image of a unit-speed geodesic $\sigma:(-\varepsilon,\varepsilon)\to M$, $\sigma(0)=q$. There is $t_0$ with $\gamma(t_0)=\sigma(s_0)$, and $\gamma'(t_0)=\pm\sigma'(s_0)$, as the tangent space is one-dimensional. By uniqueness and maximality $\gamma(t)=\sigma(s_0\pm(t-t_0))$ on the whole interval where the right side is defined, so $q\in\gamma(I)$. As $M$ is connected, $\gamma$ is surjective.

**(b)** If $\gamma$ is injective, it is a bijective local diffeomorphism with $|\gamma'|=1$, i.e. an isometry from $(I,dt^2)$ to $M$.

**(c)** Let $\gamma(t_1)=\gamma(t_2)$, $\gamma'(t_1)=\gamma'(t_2)$, $t_1\lt t_2$. By uniqueness and maximality $\gamma(t+(t_2-t_1))=\gamma(t)$ and $I=\mathbb R$; so $\gamma$ is periodic. The set of periods is a closed subgroup of $\mathbb R$, and it is discrete since $\gamma$ is locally injective; let $T\gt 0$ be its generator. $\gamma$ induces a map $\overline\gamma:\mathbb R/T\mathbb Z\to M$, a surjective local isometry. If $\gamma(s)=\gamma(t)$, then by (d) $\gamma'(s)=\gamma'(t)$, so $s-t$ is a period. So $\overline\gamma$ is injective, an isometry. $\mathbb R/T\mathbb Z$ is isometric to $\mathbb S^1(R)$ with $R=T/2\pi$ by $t\mapsto R(\cos\frac tR,\sin\frac tR)$.

**(d)** Suppose $\gamma(t_1)=\gamma(t_2)$, $\gamma'(t_1)=-\gamma'(t_2)$, $t_1\lt t_2$. The geodesics $t\mapsto\gamma(t_1+t)$ and $t\mapsto\gamma(t_2-t)$ have the same initial point and velocity, so $\gamma(t_1+t)=\gamma(t_2-t)$ on the common domain, which contains $[0,t_2-t_1]$. With $t_0=\frac{t_1+t_2}2$ and $t=\frac{t_2-t_1}2+s$ we get $\gamma(t_0+s)=\gamma(t_0-s)$ for small $s$, i.e. $\alpha\equiv\beta$. This contradicts the injectivity of $\gamma$ near $t_0$. So this case is impossible.

**Conclusion.** If $M$ is noncompact, we are in case (b), and $M$ is isometric to the open interval $I$; if $M$ is compact, (b) is impossible and by (c) $M$ is isometric to a circle. $\blacksquare$
