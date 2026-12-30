# GTM176 · Problem 2-24

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**(a)** The function $u\equiv1$ satisfies $-\Delta u=0$, so $0$ is an eigenvalue. Let $-\Delta u=\lambda u$, $u\not\equiv0$. By Green's identity on a manifold without boundary

```math
\lambda\int_Mu^2dV_g=-\int_Mu\Delta u\,dV_g=\int_M|\mathop{\mathrm{grad}}u|^2dV_g\ge0,
```

and $\int u^2\gt 0$. So $\lambda\ge0$. So all eigenvalues other than $0$ are strictly positive.

**(b)** Let $-\Delta u=\lambda u$, $-\Delta v=\mu v$, $\lambda\ne\mu$. By the second Green identity $0=\int_M(u\Delta v-v\Delta u)dV_g=(\lambda-\mu)\int_Muv\thinspace dV_g$. So $\int uv=0$. $\blacksquare$
