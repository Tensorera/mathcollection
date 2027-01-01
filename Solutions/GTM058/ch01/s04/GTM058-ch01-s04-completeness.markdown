# Chapter I, §4, embedded exercise on completeness

**Label:** Chapter I, §4, embedded exercise on completeness

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch01-s04-the-field-of-p-adic-numbers.tex#L53)

**Status:** Solved

Put $b_j=a_{jN_j}\in\mathbb Q$ and identify it with its constant class. The norm definition and the chosen row bound give $|a_j-b_j|_p=\lim_i|a_{ji}-a_{jN_j}|_p\le p^{-j}$. Hence

```math
|b_j-b_k|_p\le\max(p^{-j},|a_j-a_k|_p,p^{-k}).
```

As $j,k\to\infty$ the bound tends to zero. Thus $(b_j)$ is a rational Cauchy sequence and defines a class $b$. For any $\varepsilon>0$, on a sufficiently late tail all $|b_j-b_k|_p<\varepsilon/2$. Fixing such $j$ and passing to the limit in $k$ gives $|b_j-b|_p\le\varepsilon/2$. Finally $|a_j-b|_p\le\max(p^{-j},|b_j-b|_p)\to0$. This constructs the limit using only rational representatives.
