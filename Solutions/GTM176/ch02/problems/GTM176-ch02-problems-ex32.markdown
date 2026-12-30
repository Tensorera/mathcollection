# GTM176 · Problem 2-32

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**(a)** $\widetilde\gamma'(u)=\varphi'(u)\gamma'(\varphi(u))$. By the change of variables theorem for the diffeomorphism $t=\varphi(u)$,

```math
\int_a^bf(t)|\gamma'(t)|dt=\int_c^df(\varphi(u))|\gamma'(\varphi(u))||\varphi'(u)|du=\int_c^d\widetilde f(u)|\widetilde\gamma'(u)|du .
```

**(b)** $\gamma:[a,b]\to C$ is a diffeomorphism, orientation-preserving for the standard orientation of $[a,b]$. In the coordinate $t$ on $C$ the induced metric is $|\gamma'(t)|^2dt^2$. So by Proposition 2.41(c), $\gamma^\ast d\widetilde V=|\gamma'(t)|dt$. Hence

```math
\int_C(f\circ\gamma^{-1})d\widetilde V=\int_a^b\gamma^*\big((f\circ\gamma^{-1})d\widetilde V\big)=\int_a^bf(t)|\gamma'(t)|dt=\int_\gamma f\,ds.\qquad\blacksquare
```
