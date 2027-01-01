# 1.6.19

**Label:** 1.6.19 — computation of m₁

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch01-s19-standard-wreath-products-and-sylow-subgroups-of-the-symmetric-group.tex#L6-L40)

Let $n=\sum_{j=0}^{i-1}a_jp^j$ with $0\le a_j<p$. For $k\ge1$, the digits of index less than $k$ contribute a remainder strictly smaller than $p^k$. Hence $\lfloor n/p^k\rfloor=\sum_{j=k}^{i-1}a_jp^{j-k}$. Interchanging the finite sums gives

```math
\sum_{k\ge1}\left\lfloor\frac n{p^k}\right\rfloor=\sum_{j=1}^{i-1}a_j\sum_{k=1}^jp^{j-k}=\sum_{j=1}^{i-1}a_j(1+p+\cdots+p^{j-1})=m_1.
```

Thus the direct product constructed on the disjoint batches has exactly the $p$-part of $n!$ as its order and is Sylow.

**Source defect.** Lines 8 and 22 print $S_{pr}$ where the induction and the batches require $S_{p^r}$. For instance $p=2,r=3$ gives an iterated wreath product of order $2^7$, larger than the $2$-part $2^4$ of $6!$. The displayed computation and the induction at lines 18–32 use degree $p^r$.
