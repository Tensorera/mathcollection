# GTM176 · Problem 2-20

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**(a)** For $n=4$, $k=2$: $\ast \ast =(-1)^{4}=1$ on 2-forms. Let $\omega_\pm=\frac12(\omega\pm\ast \omega)$. Then $\ast \omega_\pm=\frac12(\ast \omega\pm\omega)=\pm\omega_\pm$ and $\omega=\omega_++\omega_-$. If $\omega=\alpha+\beta$ with $\ast \alpha=\alpha$, $\ast \beta=-\beta$, then $\ast \omega=\alpha-\beta$, so $\alpha=\omega_+$, $\beta=\omega_-$: the decomposition is unique.

**(b)** Let $\omega=\sum_{i\lt j}\omega_{ij}dx^i\wedge dx^j$. By Problem 2-19(b), $\omega$ is self-dual if and only if

```math
\omega_{12}=\omega_{34},\qquad\omega_{13}=-\omega_{24},\qquad\omega_{14}=\omega_{23},
```

and anti-self-dual if and only if the same holds with the opposite signs. So the self-dual forms are the combinations with arbitrary smooth functions $a,b,c$

```math
a(dx^1\wedge dx^2+dx^3\wedge dx^4)+b(dx^1\wedge dx^3-dx^2\wedge dx^4)+c(dx^1\wedge dx^4+dx^2\wedge dx^3),
```

and the anti-self-dual ones

```math
a(dx^1\wedge dx^2-dx^3\wedge dx^4)+b(dx^1\wedge dx^3+dx^2\wedge dx^4)+c(dx^1\wedge dx^4-dx^2\wedge dx^3).\qquad\blacksquare
```
