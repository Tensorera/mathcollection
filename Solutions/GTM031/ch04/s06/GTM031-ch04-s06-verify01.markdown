# Chapter IV, §6, verification of the matrices under an Ω-isomorphism

**Label:** Chapter IV, §6, verification of the matrices under an Ω-isomorphism

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch04-ex04-exercises.tex#L36)

**Status:** Solved

Let $\theta:R_1\to R_2$ be a linear bijection intertwining every induced operator, and let $e_1,\ldots,e_r$ be a basis of $R_1$. Its images $f_i=e_i\theta$ span by surjectivity and are independent by injectivity. If $e_iA=\sum_j a_{ij}e_j$, then

```math
 f_iA=(e_i\theta)A=(e_iA)\theta=\sum_j a_{ij}f_j.
```

The coordinate matrices are consequently identical in these paired bases, simultaneously for all $A$. Given any other basis of $R_2$, let $P$ have its coordinate rows in the $f_i$ basis. Its matrix for each operator is then $P(a_{ij})P^{-1}$. This change-of-basis matrix depends only on the chosen bases and $\theta$, so it works for the entire family.
