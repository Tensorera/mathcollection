# GTM176 · Problem 5-15

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

Let $B=\nabla^2u-\frac1n(\Delta u)g$. With $\langle\nabla^2u,g\rangle=\mathop{\mathrm{tr}}_ g\nabla^2u=\Delta u$ and $|g|^2=n$,

```math
0\le|B|^2=|\nabla^2u|^2-\frac2n(\Delta u)^2+\frac1n(\Delta u)^2=|\nabla^2u|^2-\frac1n(\Delta u)^2 .
```

So $\int_M(\Delta u)^2dV_g\le n\int_M|\nabla^2u|^2dV_g$. Since $\Delta u=-\lambda u$, by Green's identity (Problem 2-23)

```math
\int_M(\Delta u)^2dV_g=-\lambda\int_Mu\Delta u\,dV_g=\lambda\int_M|\mathop{\mathrm{grad}}u|^2dV_g .\qquad\blacksquare
```
