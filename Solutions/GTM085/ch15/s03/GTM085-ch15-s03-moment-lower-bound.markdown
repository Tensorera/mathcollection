# 15.3.1, Remark (2)

**Label:** 15.3.1, Remark (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s03-further-inequalities-involving-sidon-sets.tex#L77-L81)

For $k=1$ a single character suffices. For $k\geq2$ put $m=\lfloor k/2\rfloor$ and choose $N\geq2m$ distinct frequencies $n_j\in E$. Let $f=\sum_{j=1}^Ne^{in_jx}$. Then $\|f\|_2^2=N$. In $\int|f|^{2m}dm$ every integrated monomial is either zero or one. Choose the first ordered $m$ indices distinct and the second ordered tuple to be any permutation of the first. All $N(N-1)\cdots(N-m+1)m!$ resulting monomials integrate to one. Consequently

```math
\|f\|_{2m}^{2m}\geq(N/2)^m m!,\qquad \frac{\|f\|_k}{\|f\|_2}\geq\frac{(m!)^{1/(2m)}}{\sqrt2}\geq\sqrt{\frac{m}{2e}}.
```

Since $m\geq k/3$ for $k\geq2$, this is at least $\sqrt{k/(6e)}>2^{-5/2}\sqrt k$. Thus the asserted lower bound holds for every infinite $E$.

**Source defect.** The sharp growth in $p$ concerns (15.3.1). Formula (15.3.2) has no variable exponent.
