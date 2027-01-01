# Proposition 5.

**Label:** Proposition 5.

[Source](../../../../ConvertedLatex%28EN%29/GTM049/chapters/ch04-s04-the-rank-of-a-linear-mapping.tex#L69) · [Deferred proof](../../../../ConvertedLatex%28EN%29/GTM049/chapters/ch04-s04-the-rank-of-a-linear-mapping.tex#L71)

**Status:** Solved

Let $A$ have size $m\times n$ and $B$ size $n\times p$. Both proposed matrices have size $p\times m$. For $1\le i\le p$ and $1\le j\le m$,

```math
((AB)^t)_{ij}=(AB)_{ji}=\sum_{k=1}^n a_{jk}b_{ki}
=\sum_{k=1}^n(B^t)_{ik}(A^t)_{kj}=(B^tA^t)_{ij}.
```

Here commutativity of the ground field permits the exchange of the two entries in each summand. Equality of all entries gives $(AB)^t=B^tA^t$.
