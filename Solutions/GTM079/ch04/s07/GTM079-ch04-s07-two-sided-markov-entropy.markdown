# §4.7 (9), Theorem 4.27

**Label:** §4.7 (9), Theorem 4.27

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s07-examples.tex#L122-L130) · [Theorem 4.17](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L56)

Let $X_j$ denote the coordinate process, with stationary distribution $p$ and transition matrix $P$. The finite partition recording $X_0$ generates under all integer shifts. Therefore the entropy is its block entropy rate by Theorem 4.17.

The chain rule gives

```math
H(X_0,\ldots,X_{n-1})=H(X_0)+\sum_{r=1}^{n-1}H(X_r\mid X_0,\ldots,X_{r-1}).
```

By the Markov property the summand equals $H(X_r\mid X_{r-1})$. Stationarity, which follows from $pP=p$, gives the same value for each $r$, namely $\sum_i p_iH(P_{i,\cdot})=-\sum_{i,j}p_iP_{ij}\log P_{ij}$. Thus the block entropy is $H(p)-(n-1)\sum_{i,j}p_iP_{ij}\log P_{ij}$. Divide by $n$ and pass to the limit. Zero transitions have zero weight and contribute zero. Irreducibility and aperiodicity are not needed.

In the block expression on line 124 the second factor uses the first inverse iterate, and the subsequent inverse powers run consecutively to $n-1$.
