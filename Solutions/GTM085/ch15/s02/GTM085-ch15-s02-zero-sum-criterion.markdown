# 15.2.3, Remark (2)

**Label:** 15.2.3, Remark (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s02-construction-and-examples-of-sidon-sets.tex#L163)

Suppose $R_s(0,D)\leq B^s$ for every $s\geq1$. Omit zero and enlarge $B$ to at least one. Let $H$ be any finite set of positive absolute values occurring in $D$ and take $u=1/(2B)$. The polynomial $P_H=\prod_{m\in H}(1+ue^{imx}+ue^{-imx})$ is nonnegative because $2u\leq1$. All coefficients in its expansion are nonnegative real numbers. Its constant coefficient is bounded by

```math
\widehat P_H(0)\leq1+\sum_{s\geq1}u^sR_s(0,D)\leq2.
```

For every $n$ we have $\widehat P_H(n)\leq\widehat P_H(0)$ by positivity of the polynomial. The degree-$s$ contributions to the coefficient at $n$ are exactly $u^s$ times the number of asymmetric $s$-element representations using absolute values in $H$. Thus their number is at most $2u^{-s}\leq(4B)^s$. Exhausting the absolute values proves the Rider bound at every $n$ for $D\setminus\{0\}$.

Apply this to each piece in the finite union. After zero is removed the resulting union is Stechkin. Its symmetric closure is Stechkin, hence Sidon by 15.2.2, so the original union is Sidon by heredity and finite addition. This proves both stated conclusions under the weaker assumption.
