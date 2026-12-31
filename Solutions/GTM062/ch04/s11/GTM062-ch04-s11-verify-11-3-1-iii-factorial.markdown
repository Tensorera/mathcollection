# 11.3.1. Examples. (III). (2), (3)

**Label:** 11.3.1. Examples. (III). (2), (3)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s11-ss03-examples-of-sylow-p-subgroups.tex#L10)

**Status:** Solved

Let $e(n)=v_p(n!)$ be the largest exponent of $p$ dividing $n!$. Each multiple of $p^j$ among $1,\ldots,n$ contributes one unit to the count of factors of $p$ at level $j$. Thus $e(n)=\sum_{j\ge1}\lfloor n/p^j\rfloor$, a finite sum. This also gives $e(n)=\lfloor n/p\rfloor+e(\lfloor n/p\rfloor)$.

For the base-$p$ expansion $n=\sum_{i=0}^s a_i p^i$ with $0\le a_i<p$, division gives $\lfloor n/p^j\rfloor=\sum_{i=j}^s a_i p^{i-j}$. Interchanging the finite summations yields

```math
e(n)=\sum_{i=1}^s a_i\sum_{j=1}^i p^{i-j}=\sum_{i=1}^s a_i(1+p+\cdots+p^{i-1}).
```

This is (3), including the case $n<p$ when the sum is empty.
