# 11.4.14 (verification of (11.4.25))

**Label:** 11.4.14 (verification of (11.4.25))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s04-banach-algebras-and-their-applications.tex#L436-L450)

The local Neumann expansion at zero identifies $\phi^{(n)}(0)/n!$ with $F(x^n)$ by uniqueness of Taylor coefficients. Put $R=1/\rho'$ and $M=\max_{|z|=R}|\phi(z)|$, finite since the scalar resolvent functional is analytic on a neighborhood of the closed disk. Cauchy's formula gives

```math
|F(x^n)|=\left|\frac{1}{2\pi i}\int_{|z|=R}\frac{\phi(z)}{z^{n+1}}\,dz\right|\leq M R^{-n}=M(\rho')^n.
```

Only the local series was used to identify the derivatives. The contour estimate uses analyticity of the function itself.
