# Chapter III, §8, verification of elementary transformations I–III

**Label:** Chapter III, §8, verification of elementary transformations I–III

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch02-ex02-exercises.tex#L232)

**Status:** Solved

Write $S=(s_{ab})$ and use matrix units of the appropriate sizes. For $i\ne j$, $T_{ij}(b)=I+bE_{ij}$ gives

```math
 (T_{ij}(b)S)_{ac}=s_{ac}+b\delta_{ai}s_{jc},\qquad
 (ST_{ij}(b))_{ac}=s_{ac}+bs_{ai}\delta_{jc}.
```

Thus left multiplication adds $b$ times row $j$ to row $i$, and right multiplication adds $b$ times column $i$ to column $j$. This proves I.

For II, the diagonal entries of $D_i(c)$ are $1$ except for entry $c$ at $i$. Left multiplication multiplies each entry of row $a$ by the corresponding diagonal entry, so only row $i$ is scaled. Right multiplication likewise scales only column $i$.

For III, if $\pi$ exchanges $i,j$, then $(P_{ij}S)_{ac}=s_{\pi(a),c}$ and $(SP_{ij})_{ac}=s_{a,\pi(c)}$, proving both interchange rules. These formulas also show that the inverse operations use $-b,c^{-1}$ and the same interchange, respectively.
