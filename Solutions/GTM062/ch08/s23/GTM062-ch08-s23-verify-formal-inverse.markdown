# 23.2. The inverse series σ⁻¹.

**Label:** 23.2. The inverse series σ⁻¹.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s23-ss23-non-nilpotent-nilalgebras.tex#L41)

**Status:** Solved

Write $Y=\sum_{n\ge0}y_nt^n$ and compare coefficients in $(1-dt+\sum_{i\ge2}s_it^i)Y=1$. The constant coefficient gives $y_0=1$, and the linear coefficient gives $y_1=dy_0=d$. In degree $n\ge2$ the coefficient is $y_n-dy_{n-1}+\sum_{i=2}^ns_i y_{n-i}$, which must vanish. Therefore

```math
y_n=dy_{n-1}-\sum_{i=2}^n s_i y_{n-i}.
```

These equations determine one integer coefficient at a time, proving existence and uniqueness of the formal inverse. Only finitely many summands contribute in each degree, so the calculation needs no convergence hypothesis.
