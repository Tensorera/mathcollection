# GTM176 · Problem 2-22

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**(a)** *Orientable case.* Choose an orientation of $M$ and give $\partial M$ the induced (Stokes) orientation, for which $(E_1,\dots,E_{n-1})$ is oriented if $(N,E_1,\dots,E_{n-1})$ is oriented. By Stokes's theorem

```math
\int_M\mathop{\mathrm{div}}X\,dV_g=\int_Md(X\lrcorner dV_g)=\int_{\partial M}(X\lrcorner dV_g)|_{\partial M}.
```

On $\partial M$ write $X=\langle X,N\rangle N+X^\top$ with $X^\top$ tangent to $\partial M$. $(X^\top\lrcorner dV_g)|_ {\partial M}=0$, because $n$ vectors tangent to $\partial M$ are dependent. And $(N\lrcorner dV_g)|_ {\partial M}=dV_{\widehat g}$ (as in Problem 2-13). So $(X\lrcorner dV_g)|_ {\partial M}=\langle X,N\rangle dV_{\widehat g}$.

*Nonorientable case.* We may take $M$ connected (compact manifolds have finitely many components). Let $\pi:\widehat M\to M$ be the orientation covering, a two-sheeted smooth covering by a compact oriented manifold with boundary, and give $\widehat M$ the metric $\pi^\ast g$. $X$ lifts to a vector field $\widehat X$ with $d\pi(\widehat X)=X\circ\pi$. Since $\pi$ is a local isometry, $\mathop{\mathrm{div}}\widehat X=(\mathop{\mathrm{div}}X)\circ\pi$, the outward normals correspond, and $\langle\widehat X,\widehat N\rangle=\langle X,N\rangle\circ\pi$. $\pi$ restricts to a two-sheeted covering $\partial\widehat M\to\partial M$. As in Problem 2-14, $\int_{\widehat M}(f\circ\pi)=2\int_Mf$ and similarly on the boundary. So the theorem for $\widehat M$ divided by $2$ gives the theorem for $M$.

**(b)** Locally choose an orientation. $d(uX\lrcorner dV_g)=du\wedge(X\lrcorner dV_g)+u\thinspace d(X\lrcorner dV_g)$. Since $du\wedge dV_g=0$, $0=X\lrcorner(du\wedge dV_g)=du(X)dV_g-du\wedge(X\lrcorner dV_g)$. So $d(uX\lrcorner dV_g)=(du(X)+u\mathop{\mathrm{div}}X)dV_g$, and $du(X)=\langle\mathop{\mathrm{grad}}u,X\rangle$. This is the product rule. Integrating it over $M$ and using (a) for the field $uX$,

```math
\int_M\langle\mathop{\mathrm{grad}}u,X\rangle dV_g+\int_Mu\mathop{\mathrm{div}}X\,dV_g=\int_{\partial M}u\langle X,N\rangle dV_{\widehat g}.
```

For $M=[a,b]$, $X=v\thinspace d/dx$: $N=d/dx$ at $b$ and $-d/dx$ at $a$, the integral over $\partial M$ is a sum over two points, and the formula is

```math
\int_a^bu'v\,dx=u(b)v(b)-u(a)v(a)-\int_a^buv'\,dx,
```

the usual integration by parts. $\blacksquare$
