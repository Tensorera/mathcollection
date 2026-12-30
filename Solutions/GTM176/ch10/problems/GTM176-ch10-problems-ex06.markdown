# GTM176 · Problem 10-6

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved

In normal coordinates centered at $p$, by Problem 10-1,

```math
\det(g_{ij})=1-\tfrac13\sum_{i,k,l}R_{ikli}(p)x^kx^l+O(|x|^3)=1-\tfrac13\sum_{k,l}R_{kl}(p)x^kx^l+O(|x|^3),
```

so $\sqrt{\det g}=1-\frac16\sum R_{kl}(p)x^kx^l+O(|x|^3)$. By Problem 8-21 applied to $Q(x)=\sum R_{kl}(p)x^kx^l$, whose trace is $S(p)$, $\int_{\mathbb S^{n-1}}Q=\frac1nS(p)\alpha_{n-1}$. In polar coordinates

```math
\mathop{\mathrm{Vol}}(B_r(p))=\int_{|x|<r}\sqrt{\det g}\,dx=\frac{\alpha_{n-1}r^n}n-\frac16\int_0^r\rho^{n+1}d\rho\cdot\frac{S(p)\alpha_{n-1}}n+O(r^{n+3})=\frac{\alpha_{n-1}r^n}n\Big(1-\frac{S(p)r^2}{6(n+2)}+O(r^3)\Big).\qquad\blacksquare
```
