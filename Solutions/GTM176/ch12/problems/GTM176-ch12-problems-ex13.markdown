# GTM176 · Problem 12-13

- **Statement:** [ch12-s07-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s07-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** in (a) $\dim M\ge2$ ($\mathbb R$ is a line and has no sectional curvatures)

**(a)** Let $\gamma:\mathbb R\to M$ be a unit-speed geodesic. $m(t)=\min\lbrace \sec(\Pi):\Pi\subseteq T_{\gamma(t)}M\rbrace$ is a positive continuous function, so there is a smooth function $\alpha$ with $0\lt \alpha(t)\lt m(t)$. Let $u''+\alpha u=0$, $u(0)=1$, $u'(0)=0$.

*Zeros.* Suppose $u\gt 0$ on $(0,\infty)$. Then $u''=-\alpha u\lt 0$ there, so $u'$ is strictly decreasing, $u'(1)\lt 0$, and $u(t)\le u(1)+u'(1)(t-1)\to-\infty$, a contradiction. So $u$ has a first zero $b\gt 0$; similarly there is a last zero $a\lt 0$ to the left of $0$. $u\gt 0$ on $(a,b)$.

Let $E$ be a parallel unit normal field along $\gamma$ and $V=uE$ on $[a,b]$, a proper normal field. $D_tV=u'E$, so

```math
I(V,V)=\int_a^b\big(u'^2-u^2\sec(E,\gamma')\big)dt=\int_a^b\big(-uu''-u^2\sec(E,\gamma')\big)dt=\int_a^bu^2\big(\alpha-\sec(E,\gamma')\big)dt<0 .
```

By Corollary 10.23 $\gamma|_ {[a,b]}$ is not minimizing. So the image of $\gamma$ is not a line.

**(b)** $M=\mathbb S^2\times\mathbb R$ with the product metric: complete, with nonnegative sectional curvature (Problem 8-10(c)), not flat. $\gamma(t)=(p,t)$ is a line, since $d((p,s),(p,t))=|s-t|$. $\blacksquare$
