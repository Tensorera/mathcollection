# GTM176 · Problem 7-8

- **Statement:** [ch07-s08-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch07-s08-ex01-problems.tex)
- **Status:** Solved

($n\ge2$, since for $n=1$ the Ricci tensor is zero.) Let $-\Delta u=\lambda u$ with $\lambda\gt 0$, $u\not\equiv0$. Then $u$ is not constant on some component, so $I=\int_M|\mathop{\mathrm{grad}}u|^2dV_g\gt 0$ ($I=\lambda\int u^2$ by Green's identity). Integrate Bochner's formula over $M$. The left side gives $0$ (Problem 2-23(c)). $\mathop{\mathrm{grad}}(\Delta u)=-\lambda\mathop{\mathrm{grad}}u$. So

```math
0=\int_M|\nabla^2u|^2dV_g-\lambda I+\int_MRc(\mathop{\mathrm{grad}}u,\mathop{\mathrm{grad}}u)dV_g\ge\frac\lambda nI-\lambda I+\kappa I,
```

by Problem 5-15 and the assumption on $Rc$. Dividing by $I$: $\lambda\frac{n-1}n\ge\kappa$, i.e. $\lambda\ge\frac{n\kappa}{n-1}$. $\blacksquare$
