# 25.1.7. Lemma. (iii) Equation (2).

**Label:** 25.1.7. Lemma. (iii) Equation (2).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s25-on-algebraic-integers.tex#L120)

**Status:** Solved

Let $S=(\sigma_j(\omega_i))$. Multiplicativity of each embedding and formula (1) give

```math
(SS^T)_{ij}=\sum_l\sigma_l(\omega_i)\sigma_l(\omega_j)
=\sum_l\sigma_l(\omega_i\omega_j)
=\operatorname{tr}_{L/K}(\omega_i\omega_j).
```

The transpose is the ordinary transpose since this is the bilinear trace pairing. Taking determinants and using $\det S^T=\det S$ yields $\det(\operatorname{tr}_{L/K}(\omega_i\omega_j))=(\det S)^2$. The trace pairing is nondegenerate by pairing a nonzero element with its inverse, whose product has trace $d\ne0$. Thus the matrix of embeddings is also nonsingular.
