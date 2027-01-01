# 13.8.1(1) (the subcase q₀ > q₁)

**Label:** 13.8.1(1) (the subcase q₀ > q₁)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s08-the-marcinkiewicz-interpolation-theorem.tex#L6-L20) · [Reversed subcase](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s08-the-marcinkiewicz-interpolation-theorem.tex#L188) · [Exercise 13.10](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s11-ex01-exercises.tex#L138-L140)

Suppose $p_0<p<p_1$ and $q_1<q<q_0<\infty$. Write $F=\|f\|_p>0$ and $z=|f|/F$, so $\int z^p\,d\mu=1$. The zero input norm case follows from either weak bound. Put

```math
\rho=\frac{p/p_0-1}{q/q_0-1}=\frac{p/p_1-1}{q/q_1-1}<0.
```

Equality of the ratios follows by substituting (13.8.2). For $b>0$ choose $a=F(b/F)^{1/\rho}$. This is decreasing. Apply the weak bounds to the capped part $f_{1,a}$ at endpoint 1 and the excess $f_{2,a}$ at endpoint 0. Quasilinearity and the layer-cake formula give

```math
\|Tf\|_q^q\leq q(2\kappa)^qF^q\sum_{j=0}^1 A_j^{q_j}I_j,
```

where, after using threshold $2\kappa b$ and writing $y=b/F$,

```math
I_j=\int_0^\infty y^{q-q_j}\left(\int_X u_j(x,y)^{p_j}\,d\mu\right)^{q_j/p_j}\frac{dy}{y},
```

with $u_0=(z-y^{1/\rho})_+$ and $u_1=\min(z,y^{1/\rho})$. Write $r_j=q_j/p_j\geq1$. Minkowski's integral inequality gives

```math
I_j^{1/r_j}\leq\int_X\left(\int_0^\infty y^{q-q_j}u_j(x,y)^{q_j}\frac{dy}{y}\right)^{1/r_j}d\mu.
```

For fixed $z>0$, the excess vanishes for $y\leq z^\rho$. Thus its inner integral is at most $z^{q_0}\int_{z^\rho}^\infty y^{q-q_0}dy/y=z^{q_0+\rho(q-q_0)}/(q_0-q)$. For the capped part the magnitude equals $z$ on $0<y\leq z^\rho$ and $y^{1/\rho}$ thereafter. Its inner integral equals

```math
z^{q_1+\rho(q-q_1)}\left(\frac1{q-q_1}+\frac1{-q+q_1-q_1/\rho}\right).
```

The second denominator is positive because $q-q_1+q_1/\rho=pq_1/(p_1\rho)<0$. In both cases $q_j+\rho(q-q_j)=pq_j/p_j=pr_j$. Taking the power $1/r_j$ leaves a constant times $z^p$, and zero values of $z$ contribute zero. Thus both $I_j$ are bounded in terms of the exponents. The first inequality proves the strong $(p,q)$ estimate with the required dependence.
