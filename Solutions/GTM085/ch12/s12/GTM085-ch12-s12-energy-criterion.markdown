# 12.12.2

**Label:** 12.12.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s12-capacities-and-beurling-s-problem.tex#L33-L44)

Put $B=K_\alpha*A*A^*$. Its Fourier coefficients are $b_n=\widehat K_\alpha(n)|\widehat A(n)|^2\geq0$. If $E_\alpha(A)=\sum_n b_n<\infty$, the series $\sum_n b_ne_n$ converges absolutely and uniformly to a continuous function $f$. Fourier uniqueness identifies $B$ with $f$, and $f(0)=\sum_n b_n$.

Conversely, if $B=f$ distributionally with $f$ continuous, its Fejér means at zero satisfy

```math
\sigma_Nf(0)=\sum_n\left(1-\frac{|n|}{N+1}\right)_+b_n\longrightarrow f(0).
```

Each weight increases to one. Monotone convergence on the counting measure space gives $\sum_n b_n=f(0)<\infty$. Finally the positive asymptotic in (12.12.3) bounds $\widehat K_\alpha(n)$ above and below by positive multiples of $|n|^{\alpha-1}$ for all sufficiently large $|n|$. The finitely many remaining terms are finite, proving the equivalent criterion (12.12.5).
