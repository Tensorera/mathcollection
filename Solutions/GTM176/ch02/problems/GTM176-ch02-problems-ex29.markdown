# GTM176 · Problem 2-29

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** $M$ is a compact manifold without boundary

**(a)** On $k$-forms $d^\ast d^\ast =\pm{\ast d}{\ast }\thinspace {\ast d\ast }=\pm{\ast d\thinspace d\ast }=0$, because $\ast \ast =\pm1$ and $dd=0$. (For $k=0,1$ it is $0$ trivially, since $d^\ast =0$ on functions.)

**(b)** The integrand is a smooth function, bilinear and symmetric in $(\omega,\eta)$. $(\omega,\omega)=\int_M|\omega|^2dV_g\ge0$, with equality only if the continuous function $|\omega|^2$ vanishes identically, i.e. $\omega=0$.

**(c)** Let $\omega\in\Omega^k(M)$, $\eta\in\Omega^{k-1}(M)$. Then $\eta\wedge\ast \omega$ is an $(n-1)$-form and

```math
d(\eta\wedge*\omega)=d\eta\wedge*\omega+(-1)^{k-1}\eta\wedge d*\omega .
```

The first term is $\langle d\eta,\omega\rangle dV_g$. For the second, $d\ast \omega$ is an $(n-k+1)$-form, on which $\ast \ast =(-1)^{(n-k+1)(k-1)}$. So $d\ast \omega=(-1)^{(n-k+1)(k-1)}{\ast }({\ast d\ast }\omega)=(-1)^{(n-k+1)(k-1)}(-1)^{n(k+1)+1}\ast (d^\ast \omega)$. The total sign in front of $\eta\wedge\ast (d^\ast \omega)$ is $(-1)^e$ with

```math
e=(k-1)+(n-k+1)(k-1)+n(k+1)+1\equiv(k-1)(n-k)+n(k-1)+1\equiv-(k-1)k+1\equiv1\pmod2,
```

since $(k-1)+(n-k+1)(k-1)=(k-1)(n-k+2)\equiv(k-1)(n-k)$ and $k(k-1)$ is even. So

```math
d(\eta\wedge*\omega)=\langle d\eta,\omega\rangle dV_g-\langle\eta,d^*\omega\rangle dV_g .
```

Integrate over $M$; by Stokes's theorem the left side gives $0$. So $(\omega,d\eta)=(d^\ast \omega,\eta)$. $\blacksquare$
