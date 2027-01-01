# Lemma 4.3.

**Label:** Lemma 4.3.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch04-s04-the-homology-groups-of-a-cw-complex.tex#L200-L210)

Set $Z_n=\ker d_n$ and $B_n=\operatorname{im}d_{n+1}$. Since the complex is finite, its chain groups have finite rank and so do their subgroups and quotients by property (a). The short exact sequences $0\to Z_n\to C_n\to B_{n-1}\to0$ and $0\to B_n\to Z_n\to H_n\to0$ give by (b)

```math
r(C_n)=r(H_n)+r(B_n)+r(B_{n-1}).
```

Multiply by $(-1)^n$ and sum over all degrees. The two boundary sums cancel after shifting the index by one. All sums are finite and the outside boundary groups vanish. This proves $\sum_n(-1)^nr(C_n)=\sum_n(-1)^nr(H_n)$. Since cellular and singular homology agree, the resulting Euler characteristic depends only on the underlying space.
