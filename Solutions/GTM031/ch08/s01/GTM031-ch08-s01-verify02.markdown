# Chapter VIII, §1, verification of (4) and (5)

**Label:** Chapter VIII, §1, verification of (4) and (5)

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch08-the-ring-of-linear-transformations-cont02.tex#L32)

**Status:** Solved

By definition $e_r\bar a=ae_r$. Left linearity of the transformations gives

```math
 e_r\bar aE_{ij}=a\delta_{ir}e_j=e_rE_{ij}\bar a.
```

This proves (4) by equality on the basis. If $e_iA=\sum_j a_{ij}e_j$, then

```math
 e_r\left(\sum_{i,j}\bar a_{ij}E_{ij}\right)
 =\sum_{i,j}a_{ij}\delta_{ir}e_j=\sum_j a_{rj}e_j=e_rA.
```

Thus $A=\sum_{i,j}\bar a_{ij}E_{ij}$. Commuting each coefficient past its matrix unit by (4) gives the second expression in (5). These computations use the coordinatewise right multiplication represented by $\bar a$, which is linear even for a noncentral $a$.
