# 16.3.8 Remark (2) (partial summation test)

**Label:** 16.3.8 Remark (2) (partial summation test)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L308)

Write $a_j=\phi(j)$, $d_j=a_j-a_{j+1}$ and $F_j=(j+1)^{-1}\sum_{r=0}^jD_r$. For the even symbol, summation by parts twice yields, for $N\geq2$,

$$K_N=\sum_{j=0}^{N-2}(j+1)(d_j-d_{j+1})F_j+Nd_{N-1}F_{N-1}+a_ND_N.$$

The first sum has uniformly bounded $L^1$ norm by the second-difference assumption and $\|F_j\|_1=1$. As $a_j\to0$, also $d_j\to0$, so $N|d_{N-1}|\leq\sum_{j\geq N-1}(j+1)|d_j-d_{j+1}|$. Finally $|a_N|\|D_N\|_1=O(1)$ by the assumed logarithmic decay. Thus $\sup_N\|K_N\|_1<\infty$. Taking a weak-star measure limit identifies the symbol as a measure transform satisfying (16.3.15). The choice of the zero coefficient changes only a constant term.
