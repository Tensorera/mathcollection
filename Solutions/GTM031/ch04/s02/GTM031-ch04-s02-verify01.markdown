# Chapter IV, §2, direct verification of linearity of A_E

**Label:** Chapter IV, §2, direct verification of linearity of A_E

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch04-ex02-exercises.tex#L62)

**Status:** Solved

Let $E$ project onto the invariant subspace $S$ and put $K=AE-EA$. Both $xAE$ and $xEA$ belong to $S$, the latter by invariance. For $s\in S$, $sK=(sA)E-sA=0$. Consequently $xK$ depends only on $\bar x=x+S$ and defines a map $A_E:V/S\to S$.

For left scalars $a,b$,

```math
 (a\bar x+b\bar y)A_E=(ax+by)K=a(xK)+b(yK)=a(\bar x A_E)+b(\bar y A_E).
```

This proves linearity. If $P$ is the quotient map, then $xPA_E=xK$ for every $x$, giving $PA_E=AE-EA$.
