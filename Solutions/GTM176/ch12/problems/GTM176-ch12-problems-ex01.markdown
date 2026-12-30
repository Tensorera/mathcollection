# GTM176 · Problem 12-1

- **Statement:** [ch12-s07-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s07-ex01-problems.tex)
- **Status:** Solved

Let $c$ be the curvature and $M_c$ the model space of dimension $n\ge2$ with curvature $c$ (for $n=1$ an isometric immersion $M\to\mathbb R$ is given by an arc length parameter). $M_c$ is frame-homogeneous, and an isometry of it is determined by its value and differential at one point.

*Germs.* Let $\mathcal G$ be the set of pairs $(x,[\varphi])$, $x\in M$, $[\varphi]$ the germ at $x$ of a local isometry from a neighborhood of $x$ to $M_c$; $\pi:\mathcal G\to M$, $\pi(x,[\varphi])=x$. Let $B$ be a sufficiently small geodesic ball around a point of $M$. By Corollary 10.15 there is an isometry $\psi$ from $B$ onto a geodesic ball in $M_c$. If $x\in B$ and $\varphi$ is a local isometry near $x$, then $\varphi\circ\psi^{-1}$ is a local isometry of $M_c$ near $\psi(x)$; by frame-homogeneity there is $F\in\mathop{\mathrm{Iso}}(M_c)$ with the same value and differential at $\psi(x)$, and by Proposition 5.22 $\varphi=F\circ\psi$ near $x$. $F$ is uniquely determined by the germ. So

```math
B\times\mathop{\mathrm{Iso}}(M_c)\to\pi^{-1}(B),\qquad(x,F)\mapsto(x,[F\circ\psi]_x),
```

is a bijection. Give $\mathop{\mathrm{Iso}}(M_c)$ the discrete topology and $\mathcal G$ the topology for which all these bijections are homeomorphisms onto open sets; on overlaps of two balls the transition is $(x,F)\mapsto(x,F\circ F_0)$ with $F_0$ locally constant (the germs of $\psi\circ\psi'^{-1}$ are germs of isometries of $M_c$ which are locally constant in $x$). So $\pi$ is a covering map.

*Global section.* $M$ is simply connected, so $\pi$ maps each component of $\mathcal G$ homeomorphically onto $M$. So there is a continuous section $x\mapsto(x,[\varphi_x])$. Define $f(x)=\varphi_x(x)$. On each ball $B$ as above the section is $x\mapsto(x,[F\circ\psi]_ x)$ with a constant $F$, so $f=F\circ\psi$ on $B$. So $f:M\to M_c$ is a local isometry, i.e. an isometric immersion. $\blacksquare$
