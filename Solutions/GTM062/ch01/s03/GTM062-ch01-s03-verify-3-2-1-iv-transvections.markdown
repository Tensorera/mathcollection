# 3.2.1. Examples. (IV). (9), (10)

**Label:** 3.2.1. Examples. (IV). (9), (10)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s03-ss02-the-commutator-subgroup.tex#L80) · [Matrix units](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch01-s03-ss01-the-center.tex#L31)

**Status:** Solved

Put $X=\alpha e_{ik}$ and $Y=\beta e_{kj}$ with $i,j,k$ distinct. Then $X^2=Y^2=YX=0$ and $XY=\alpha\beta e_{ij}$. Expansion gives

```math
(I-X)(I-Y)(I+X)(I+Y)=I+XY=t_{ij}(\alpha\beta),
```

which is (9). For $D=\operatorname{diag}(\beta_1,\ldots,\beta_n)$ with all entries nonzero, $D^{-1}e_{ij}D=(\beta_j/\beta_i)e_{ij}$. Hence

```math
[t_{ij}(\alpha),D]=t_{ij}(-\alpha)t_{ij}(\alpha\beta_j/\beta_i)=t_{ij}(\alpha(\beta_j/\beta_i-1)).
```

This proves (10). In particular a ratio different from one permits any desired transvection coefficient by division by the nonzero factor.
