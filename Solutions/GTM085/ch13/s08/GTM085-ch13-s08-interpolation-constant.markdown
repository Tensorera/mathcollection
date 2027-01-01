# 13.8.2(3)

**Label:** 13.8.2(3)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s08-the-marcinkiewicz-interpolation-theorem.tex#L287-L296) · [Interpolation theorem](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s08-the-marcinkiewicz-interpolation-theorem.tex#L6-L20)

Here is an explicit estimate for finite distinct $q_0,q_1$. Write $F=\|f\|_p$, $z=|f|/F$, and assume $F,A_0,A_1>0$. Set $D=F(A_0^{q_0}/A_1^{q_1})^{1/(q_0-q_1)}$. Then for either $j$,

```math
(A_jF)^{q_j}D^{q-q_j}=F^q(A_0^tA_1^{1-t})^q,
```

as follows from $1/q=t/q_0+(1-t)/q_1$. If $p_0=p_1$, integrate the smaller of the two weak bounds, splitting at $b=D$. This gives the factor $q\sum_j|q-q_j|^{-1}$ in the $q$th power.

For distinct input exponents put $\rho=(p/p_j-1)/(q/q_j-1)$, independent of $j$. At output threshold $2\kappa Dy$, split $f$ at magnitude $Fy^{1/\rho}$. Assign the capped part to the endpoint with larger $p_j$ and the excess to the smaller. Let $u_j$ denote the assigned magnitude divided by $F$, and $r_j=q_j/p_j\geq1$. Layer cake and the weak estimates give

```math
\|Tf\|_q^q\leq q(2\kappa)^qF^q(A_0^tA_1^{1-t})^q\sum_jI_j,
\qquad I_j=\int_0^\infty y^{q-q_j}\left(\int u_j^{p_j}\,d\mu\right)^{r_j}\frac{dy}{y}.
```

A useful precise bound follows by applying Minkowski in the layer variable of $u_j^{p_j}$. Write $D_z(s)=\mu\{z>s\}$. For the cap, $\int u_j^{p_j}d\mu=p_j\int_0^{y^{1/\rho}}s^{p_j-1}D_z(s)\,ds$. For the excess, $(z-a)_+^{p_j}\leq(z^{p_j}-a^{p_j})_+$ for $p_j\geq1$, giving the upper bound $p_j\int_{y^{1/\rho}}^\infty s^{p_j-1}D_z(s)\,ds$. In either case the inner $y$-range for fixed $s$ is the half-line ending or beginning at $s^\rho$ on which $y^{q-q_j}dy/y$ is integrable. Its integral is $s^{\rho(q-q_j)}/|q-q_j|$. Minkowski thus gives

```math
I_j^{1/r_j}\leq\frac{p_j}{|q-q_j|^{1/r_j}}\int_0^\infty s^{p_j-1+\rho(q-q_j)/r_j}D_z(s)\,ds
=\frac{p_j/p}{|q-q_j|^{1/r_j}},
```

because the exponent is $p-1$ and $\int z^p=1$. Therefore $\|T\|_{p,q}\leq K A_0^t A_1^{1-t}$ with

```math
K^q=(2\kappa)^q q\sum_{j=0}^1\frac{(p_j/p)^{q_j/p_j}}{|q-q_j|}.
```

This also covers equal input exponents upon using the preceding direct bound and taking $\kappa\geq1$, which is always permissible. Zero endpoint constants force the operator to vanish almost everywhere on its domain. No optimality of this estimate is asserted.
