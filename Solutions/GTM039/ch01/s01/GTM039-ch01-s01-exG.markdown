# GTM039 · 1.1.G

- **Statement:** [ch01-s01-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s01-ex01-exercises.tex)
- **Status:** Solved

Let $x_n\to x$ be self-adjoint elements. There is $R$ with $\Vert x_n\Vert \le R$ and $\Vert x\Vert \le R$. All spectra lie in $I=[-R,R]$. Let $\varepsilon\gt 0$. By Weierstrass's theorem there is a polynomial $p$ with $|f-p|\le\varepsilon$ on $I$. For self-adjoint $y$ with $\Vert y\Vert \le R$ we have $\Vert f(y)-p(y)\Vert =\sup_{\mathop{\mathrm{sp}}(y)}|f-p|\le\varepsilon$. So

```math
\|f(x_n)-f(x)\|\le2\varepsilon+\|p(x_n)-p(x)\|.
```

Since addition and multiplication in $A$ are continuous, $p(x_n)\to p(x)$. So $\limsup\Vert f(x_n)-f(x)\Vert \le2\varepsilon$ for every $\varepsilon\gt 0$. $\blacksquare$
