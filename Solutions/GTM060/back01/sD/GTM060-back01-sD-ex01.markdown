# GTM060 · App. 1 D, 1

- **Statement:** [back01-ss04-d-higher-dimensional-parallel-translation.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss04-d-higher-dimensional-parallel-translation.tex)
- **Status:** Solved

By the definition of parallel translation along a geodesic arc, the vector tangent to the geodesic goes to the tangent vector, and a vector $v$ is taken to the vector of the same length with the same angle with the geodesic in the plane obtained by the limiting procedure. In local coordinates, as can be calculated from the construction (see also subsection G), the translated vector $\zeta(t)$ along a curve $x(t)$ satisfies a linear differential equation

```math
\dot\zeta^k=-\sum\Gamma^k_{ij}(x(t))\,\dot x_i\,\zeta^j .
```

**Linearity.** The solution $\zeta(t_1)$ depends linearly on the initial value $\zeta(t_0)$, and the correspondence is one-to-one, since the equation can be solved from $t_1$ back to $t_0$. So translation along the path is a linear isomorphism $TM_{x(t_0)}\to TM_{x(t_1)}$.

**Isometry.** On each geodesic arc the length of the vector is preserved by the definition. So it is preserved under translation along a broken geodesic, and in the limit under translation along every smooth curve. A linear map preserving lengths preserves scalar products, since $\langle u,v\rangle=\frac14(|u+v|^2-|u-v|^2)$. So parallel translation is a linear isometric operator. $\blacksquare$
