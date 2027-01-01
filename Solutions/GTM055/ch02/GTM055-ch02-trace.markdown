# Chapter 2 · Verification of the trace identities

**Label:** tr is linear and that $\operatorname{tr}(AB)=\operatorname{tr}(BA)$

[Unnumbered verification](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L391)

**Status:** Solved

For square matrices of the same order, summing the diagonal entries gives $\operatorname{tr}(\alpha A+\beta B)=\sum_i(\alpha a_{ii}+\beta b_{ii})=\alpha\operatorname{tr}A+\beta\operatorname{tr}B$. By matrix multiplication and interchange of finite sums,

```math
\operatorname{tr}(AB)=\sum_i\sum_j a_{ij}b_{ji}=\sum_j\sum_i b_{ji}a_{ij}=\operatorname{tr}(BA).
```

The middle equality uses commutativity of the scalar field. The same calculation works for rectangular matrices of complementary sizes.
