# 16.3.8 Remark (2) (the first-difference criterion)

**Label:** 16.3.8 Remark (2) (the first-difference criterion)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L298)

The displayed condition cannot characterize all even symbols as printed. Let $\phi(0)=0$ and $\phi(\pm n)=(-1)^n/n$ for $n\geq1$. The sequence is square summable, so it is the transform of an $L^2$ function $\mu$ and $\sup_N\|D_N*\mu\|_1\leq\|\mu\|_2$ by Plancherel. Yet $|\phi(\nu)-\phi(\nu+1)|=1/\nu+1/(\nu+1)$, making every displayed inner tail infinite. Thus necessity fails.

There is also a missing decay qualification if the formula is read as sufficient on its own. Set $\phi(\pm n)=1$ for $n\geq1$ and $\phi(0)=0$. All the displayed differences vanish, whereas the kernels $D_N-1$ have unbounded $L^1$ norms.

With the additional assumption $\phi(n)\to0$, the displayed condition is sufficient. Interchanging nonnegative sums gives $\sum_{j\geq1}H_j|\Delta\phi(j)|<\infty$, where $H_j=\sum_{n=1}^j1/n$. Summation by parts writes the symmetric partial kernel as a constant plus $\sum_{j<N}\Delta\phi(j)D_j+\phi(N)D_N$. Since $\|D_j\|_1=O(H_j)$ for $j\geq1$ and $H_N|\phi(N)|\leq\sum_{j\geq N}H_j|\Delta\phi(j)|$, the norms are uniformly bounded.
