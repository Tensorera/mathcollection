# Chapter IX, §4, verification of the change of basis formula

**Label:** Chapter IX, §4, verification of the change of basis formula

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch09-infinite-dimensional-vector-spaces-cont02.tex#L112)

**Status:** Solved

Let $M=(\mu_{ki})$ and $N=(\nu_{ik})$ be the two coordinate matrices in (4). Substituting each expansion into the other gives $MN=NM=1$ by uniqueness of coordinates. Conversely, a row finite matrix with a row finite inverse produces a basis by these same identities, which give spanning and independence. Now

```math
f_kA=\sum_i\mu_{ki}e_iA=\sum_{i,j,l}\mu_{ki}\alpha_{ij}\nu_{jl}f_l.
```

For fixed $k$ only finitely many terms occur, by successive row finiteness. The coefficient matrix is therefore $M(\alpha)N=M(\alpha)M^{-1}$, in the indicated order even over a noncommutative division ring.
