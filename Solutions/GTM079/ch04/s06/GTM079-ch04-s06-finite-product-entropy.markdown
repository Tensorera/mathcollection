# Remark after Theorem 4.23

**Label:** Remark after Theorem 4.23

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L247)

For $r\ge1$ probability-preserving transformations $T_i$, the product of the first $r-1$ is probability-preserving by the rectangle calculation. Group the product of all $r$ into this first factor and $T_r$. Under the canonical coordinate regrouping the measure and dynamics are unchanged. Theorem 4.23 gives

```math
h\left(\prod_{i=1}^rT_i\right)=h\left(\prod_{i=1}^{r-1}T_i\right)+h(T_r).
```

Starting from the tautological case $r=1$, induction proves $h(\prod_{i=1}^rT_i)=\sum_{i=1}^rh(T_i)$. All terms are nonnegative, so the identity remains meaningful if any factor has infinite entropy.
