# GTM164 · Exercise A.20

- **Statement:** [back01-s11-a-10-exercises.tex](../../../ConvertedLatex%28EN%29/GTM164/chapters/back01-s11-a-10-exercises.tex)
- **Status:** Solved

Let $a_k=\frac{(-1)^{k-1}}k$. The factors for $k=2m$ and $k=2m+1$ give

```math
\Big(1-\frac1{2m}\Big)\Big(1+\frac1{2m+1}\Big)=\frac{(2m-1)(2m+2)}{2m(2m+1)}=1-\frac1{m(2m+1)}.
```

$\sum_m\frac1{m(2m+1)}$ converges and all these factors are positive ($\frac23$ for $m=1$), so the partial products $\prod_{k=2}^{2n+1}(1+a_k)$ converge to a positive number. The partial products up to $2n+2$ differ from these by the factor $1-\frac1{2n+2}\to1$. So the product converges. $\sum|a_k|=\sum\frac1k$ diverges, so it does not converge absolutely. $\blacksquare$
