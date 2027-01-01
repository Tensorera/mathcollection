# Chapter III, §4 — Verification of (15)

**Label:** Chapter III, §4, verification of (15)

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch03-ex07-exercises.tex#L90)

**Status:** Solved

Let $z=x+y$ denote Witt addition. By its definition, $w_\nu(z)=w_\nu(x)+w_\nu(y)$ for $w_\nu(a)=\sum_{i=0}^{\nu}p^ia_i^{p^{\nu-i}}$. Solving for $z_\nu$ gives

```math
z_\nu=x_\nu+y_\nu+p^{-\nu}\sum_{i<\nu}p^i\left(x_i^{p^{\nu-i}}+y_i^{p^{\nu-i}}-z_i^{p^{\nu-i}}\right).
```

For $\nu=0$ this reads $z_0=x_0+y_0$. Inductively each $z_i$ with $i<\nu$ is a rational-coefficient polynomial in the variables of indices at most $i$. The remaining sum therefore defines the required $f_\nu$ in the lower-index variables only. This proves the triangular form (15) before the subsequent integrality argument.
