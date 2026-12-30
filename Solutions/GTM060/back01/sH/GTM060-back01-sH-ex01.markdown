# GTM060 · App. 1 H, 1

- **Statement:** [back01-ss08-h-the-jacobi-equation.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss08-h-the-jacobi-equation.tex)
- **Status:** Solved

**The equation.** Let $x(t,\alpha)$ be a smooth family of geodesics, $v=\partial x/\partial t$, $\xi=\partial x/\partial\alpha$. For vector fields along the map $(t,\alpha)\mapsto x(t,\alpha)$ denote by $D/Dt$ and $D/D\alpha$ the covariant derivatives in the directions $v$ and $\xi$; in coordinates $\frac{D\zeta^k}{Dt}=\frac{\partial\zeta^k}{\partial t}+\sum\Gamma^k_{ij}\frac{\partial x_i}{\partial t}\zeta^j$.

(a) $\frac{D\xi}{Dt}=\frac{Dv}{D\alpha}$: in coordinates both sides are $\frac{\partial^2x_k}{\partial t\partial\alpha}+\sum\Gamma_{ij}^k\frac{\partial x_i}{\partial t}\frac{\partial x_j}{\partial\alpha}$, by the symmetry of $\Gamma$.

(b) For any field $\zeta$ along the map, $\frac D{Dt}\frac{D\zeta}{D\alpha}-\frac D{D\alpha}\frac{D\zeta}{Dt}=-\Omega(v,\xi)\zeta$. Indeed, where $v,\xi$ are independent they extend to commuting fields and this is Problem 2 of subsection G; in general both sides are given in coordinates by the same expression, namely the one with $\partial_i\Gamma_{jk}^m$ and $\Gamma\Gamma$ of Problem 4, bilinear in $v,\xi$.

(c) $\frac{Dv}{Dt}=0$, since the curves $\alpha=$ const are geodesics (the velocity is translated parallelly).

Hence

```math
\frac{D^2\xi}{Dt^2}=\frac D{Dt}\frac{Dv}{D\alpha}=\frac D{D\alpha}\frac{Dv}{Dt}-\Omega(v,\xi)v=-\Omega(v,\xi)v .
```

**The converse.** Let $\xi(t)$, on a (compact) segment of the geodesic $x(t)$, be a solution of (4). A solution of this linear equation of the second order is determined by $\xi(0)$ and $\frac{D\xi}{Dt}(0)$. Choose a curve $c(\alpha)$ with $c(0)=x(0)$, $c'(0)=\xi(0)$, and a vector field $V(\alpha)$ along it with $V(0)=v(0)$, $\frac{DV}{D\alpha}(0)=\frac{D\xi}{Dt}(0)$. (E.g. $V(\alpha)$ is the parallel translation along $c$ of $v(0)+\alpha\frac{D\xi}{Dt}(0)$.) Let $x(t,\alpha)$ be the geodesic with $x(0,\alpha)=c(\alpha)$ and initial velocity $V(\alpha)$. Its field of variation $\tilde\xi$ satisfies (4) by the first part, $\tilde\xi(0)=c'(0)=\xi(0)$, and by (a) $\frac{D\tilde\xi}{Dt}(0)=\frac{DV}{D\alpha}(0)=\frac{D\xi}{Dt}(0)$. So $\tilde\xi=\xi$. $\blacksquare$
