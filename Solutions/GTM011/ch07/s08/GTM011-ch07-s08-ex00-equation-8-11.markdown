# GTM011 · 7.8 · Equation 8.11

- **Statement:** [Equation 8.11 — ch07-s08-ss05-proposition-for-re-z-1.tex](../../../../ConvertedLatex%28EN%29/GTM011/chapters/ch07-s08-ss05-proposition-for-re-z-1.tex)
- **Status:** Solved

For $x=\Re z\in(-1,0)$, substitution $t=2\pi n s$ gives
```math
\sum_{n\ge1}\int_0^\infty\left|\frac{t^z}{t^2+4\pi^2n^2}\right|dt
=(2\pi)^{x-1}\sum_{n\ge1}n^{x-1}\int_0^\infty\frac{s^x}{1+s^2}\,ds.
```
The series converges since $x-1<-1$. The integral converges by comparison with $s^x$ at zero and $s^{x-2}$ at infinity. Absolute integrability permits the interchange.
