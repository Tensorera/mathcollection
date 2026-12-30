# GTM176 · Exercise 2.48

- **Statement:** [ch02-s17-lengths-and-distances.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s17-lengths-and-distances.tex)
- **Status:** Solved

Let $\gamma:[a,b]\to M$ be admissible, with $\gamma$ smooth and regular on the intervals of a partition $(a_0,\dots,a_k)$, and $L_g(\gamma)=\int_a^b|\gamma'(t)|dt$; the integrand is bounded and continuous except at finitely many points.

**(a)** This is the additivity of the integral; the restrictions of $\gamma$ to $[a,c]$, $[c,b]$ are admissible.

**(b)** Let $\widetilde\gamma=\gamma\circ\varphi$, where $\varphi:[c,d]\to[a,b]$ is a homeomorphism that is a diffeomorphism on the intervals of a partition. By (a) it is enough to treat one subinterval on which $\varphi$ and $\gamma$ are smooth. There $\widetilde\gamma'(u)=\varphi'(u)\gamma'(\varphi(u))$ and $\varphi'$ has constant sign. By the change of variables $t=\varphi(u)$, $\int|\widetilde\gamma'(u)|du=\int|\gamma'(\varphi(u))||\varphi'(u)|du=\int|\gamma'(t)|dt$.

**(c)** $(\varphi\circ\gamma)'(t)=d\varphi(\gamma'(t))$ and $|d\varphi(v)|_ {\widetilde g}=|v|_ g$ because $\varphi^\ast \widetilde g=g$. So the integrands are equal and $L_g(\gamma)=L_{\widetilde g}(\varphi\circ\gamma)$. $\blacksquare$
