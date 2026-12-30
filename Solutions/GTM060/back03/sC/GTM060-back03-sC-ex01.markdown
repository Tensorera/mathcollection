# GTM060 · App. 3 C, 1

- **Statement:** [back03-ss03-c-symplectic-structure-on-algebraic-manifolds.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back03-ss03-c-symplectic-structure-on-algebraic-manifolds.tex)
- **Status:** Solved

Take $z=(1,w)$ in $\mathbb C^2$, $w=x+iy$. A tangent vector of $\mathbb{CP}^1$ with $dw=\dot w$ is the image of $\xi=(0,\dot w)$. By formula (3), with $\langle\xi_1,\xi_2\rangle=\dot w_1\overline{\dot w_2}$, $\langle z,z\rangle=1+|w|^2$, $\langle\xi_1,z\rangle=\dot w_1\bar w$, $\langle z,\xi_2\rangle=w\overline{\dot w_2}$,

```math
\langle\zeta_1,\zeta_2\rangle=\frac{\dot w_1\overline{\dot w_2}(1+|w|^2)-\dot w_1\bar ww\overline{\dot w_2}}{(1+|w|^2)^2}=\frac{\dot w_1\overline{\dot w_2}}{(1+|w|^2)^2}.
```

With $\dot w_k=\dot x_k+i\dot y_k$, $-\mathop{\mathrm{Im}}(\dot w_1\overline{\dot w_2})=\dot x_1\dot y_2-\dot y_1\dot x_2=(dx\wedge dy)(\zeta_1,\zeta_2)$. So

```math
\Omega=-\frac1\pi\mathop{\mathrm{Im}}\langle\cdot,\cdot\rangle=\frac1\pi\,\frac{dx\wedge dy}{(1+x^2+y^2)^2}.
```

The orientation is the usual one. The integral over $\mathbb{CP}^1$ (the chart omits one point) is $\frac1\pi\int_0^\infty\frac{2\pi r\thinspace dr}{(1+r^2)^2}=1$. $\blacksquare$
