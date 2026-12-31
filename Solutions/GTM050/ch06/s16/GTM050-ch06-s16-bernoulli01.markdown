# 6.16 — Bernoulli-number verification for 31

**Label:** Embedded verification for λ = 31

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/ch06-s16-divisibility-of-the-first-factor-by-lambda.tex#L48)

**Status:** Solved

Compute in $\mathbb F_{31}$ starting with $b_0=1$ and using $b_m=-(m+1)^{-1}\sum_{k=0}^{m-1}\binom{m+1}{k}b_k$ for $1\le m\le28$. This recurrence follows by expanding $B_{m+1}(1)-B_{m+1}(0)=0$, and no denominator vanishes in this range. In increasing even order from 2 to 28 it gives

```math
26,1,17,1,9,11,27,14,23,13,22,14,8,14.
```

All are nonzero, so none of the corresponding numerators is divisible by 31. The formula in the text therefore gives nonzero $\psi(3^n)$ modulo 31 at every odd $n$ from 1 through 27.
