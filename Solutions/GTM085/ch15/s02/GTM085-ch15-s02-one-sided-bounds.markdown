# 15.2.6 (one-sided bounds and positive measures)

**Label:** 15.2.6 (one-sided bounds and positive measures)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s02-construction-and-examples-of-sidon-sets.tex#L215-L255)

**Source defect.** A positive measure has Hermitian Fourier coefficients. It cannot approximate arbitrary opposite real signs assigned to $n$ and $-n$ with error strictly below one. Thus the positive-measure assertion for arbitrary sign data at lines 223–226 requires a different reduction.

Put $D=E\cup(-E)$, which is symmetric Stechkin. The real and imaginary parts of $f$ are real-valued $D$-spectral functions. Treat each separately, reversing its sign if necessary to obtain a real function $h\leq M$ almost everywhere with $M\geq0$. Remove the mean, increasing $M$ if needed, so only nonzero frequencies remain. It suffices to show $\widehat h\in\ell^1$.

Choose Hermitian phase data $u(n)=\overline{\widehat h(n)}/|\widehat h(n)|$ where the coefficient is nonzero, and set $u(n)=1$ otherwise. On symmetric disjoint Rider pieces use the positive Riesz factors

```math
1+b u(n)e^{inx}+b\overline{u(n)}e^{-inx}=1+2b\operatorname{Re}(u(n)e^{inx}),
```

with positive representatives $n$ and $b=1/(3tB^2)$ as in 15.2.2. Each factor is nonnegative, and the higher-degree terms have the same magnitude bounds as there because $|u|=1$. The singleton terms give exactly $bu$ on the piece. Taking weak-star limits, summing and dividing by $b$ gives a positive measure $\mu$ with $|\widehat\mu-u|\leq1/2$ on $D\setminus\{0\}$. Therefore $\operatorname{Re}(\widehat\mu(n)\widehat h(n))\geq|\widehat h(n)|/2$.

Positivity gives $\mu*h\leq M\|\mu\|$ almost everywhere. Apply the nonnegative Fejér kernels and evaluate at zero to obtain $\tfrac12\sum_n(1-|n|/(N+1))_+|\widehat h(n)|\leq M\|\mu\|$. Monotone convergence proves absolute summability. Restoring the mean and the signs and combining the two components proves the full claim.
