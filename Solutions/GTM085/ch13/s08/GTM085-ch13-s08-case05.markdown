# 13.8.1(5)

**Label:** 13.8.1(5)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s08-the-marcinkiewicz-interpolation-theorem.tex#L277) · [Exercise 13.13](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s11-ex01-exercises.tex#L177-L183)

Here $p_0<p<p_1\leq q_1<\infty$, $q_0=\infty$ and $q=q_1/(1-t)>q_1$. Write $F=\|f\|_p$, $z=|f|/F$ and assume $F,A_0,A_1>0$, the zero cases being immediate. Set $d=(p-p_0)/p_0>0$. For $y>0$ truncate at $a=Fy^{-1/d}$. The excess satisfies

```math
\|f_{2,a}\|_{p_0}^{p_0}\leq F^{p_0}\int_{z>y^{-1/d}}z^{p_0}\,d\mu\leq F^{p_0}y^{p_0},
```

since $\int z^p=1$. The endpoint $q_0=\infty$ therefore makes its image bounded by $A_0Fy$. Quasilinearity and the other weak bound give

```math
D_{Tf}(2\kappa A_0Fy)\leq(A_1/A_0)^{q_1}y^{-q_1}\left(\int\min(z,y^{-1/d})^{p_1}\,d\mu\right)^{q_1/p_1}.
```

Put $r=q_1/p_1\geq1$. By layer cake it suffices to bound the integral $I$ of the parenthesis to power $r$ against $y^{q-q_1}dy/y$. Minkowski gives

```math
I^{1/r}\leq\int\left(\int_0^\infty y^{q-q_1}\min(z,y^{-1/d})^{q_1}\frac{dy}{y}\right)^{1/r}d\mu.
```

For $z>0$ split the inner integral at $y=z^{-d}$. Its value is $z^{q_1-d(q-q_1)}[(q-q_1)^{-1}+(q_1/d-q+q_1)^{-1}]$. The interpolation relations give $d(q-q_1)=q_1(1-p/p_1)$, so the second denominator is positive and the exponent of $z$ is $pr$. Thus $I$ is bounded by an exponent-dependent constant. The layer-cake estimate now gives $\|Tf\|_q\leq C A_0^{1-q_1/q}A_1^{q_1/q}F=C A_0^tA_1^{1-t}F$, as claimed.
