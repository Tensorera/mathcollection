# 12.12.7(5) (verification of (12.12.13))

**Label:** 12.12.7(5) (verification of (12.12.13))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s12-capacities-and-beurling-s-problem.tex#L185-L197)

Let $a=\alpha/2>0$. The binomial series gives the increasing polynomial approximants

```math
P_N(t)=\sum_{k=0}^N\frac{(a)_k}{k!}\cos^{2k}(t/2)\uparrow(1-\cos^2(t/2))^{-a}=K_\alpha(t),
```

where $(a)_0=1$ and $(a)_k=a(a+1)\cdots(a+k-1)$. At multiples of $2\pi$ the limit is infinite, as follows by letting a real argument increase to one in the binomial series with positive coefficients. Each power $\cos^{2k}(t/2)=2^{-2k}\sum_{j=0}^{2k}\binom{2k}{j}e^{i(k-j)t}$ has nonnegative Fourier coefficients. Thus $\widehat P_N(n)$ increases for each $n$ and converges to $\widehat K_\alpha(n)$ by dominated convergence against normalized Haar measure, since $K_\alpha\in L^1$.

For any finite positive measure $\mu$, finite expansion and conjugate symmetry give

```math
\iint P_N(x-y)\,d\mu(x)d\mu(y)=\sum_n\widehat P_N(n)|\widehat\mu(n)|^2.
```

Monotone convergence for the product measure on the left and counting measure on the right proves (12.12.13), with equality also when both sides are infinite. This argument handles atoms without evaluating a conditionally convergent Fourier expansion on the diagonal.
