# 16.3.4 Remarks (direct proof without 16.3.1)

**Label:** 16.3.4 Remarks (direct proof without 16.3.1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L127)

Choose Fejér kernels $F_j$ and set $k_j=UF_j$. Since $\|F_j\|_1=1$, the sequence is bounded in $L^p$. Extract a subsequence converging to $k$ weakly for $1<p<\infty$ or weak-star for $p=\infty$. The latter extraction uses separability of $L^1$.

For every $f\in L^1$, the multiplier convolution identity gives $k_j*f=U(F_j*f)$. The right side converges in $L^p$ to $Uf$ since $F_j*f\to f$ in $L^1$. For each smooth test function $g$, Fubini gives $\int(k_j*f)g\,dm=\int k_j(\check f*g)\,dm$. Here $\check f*g$ is continuous and hence belongs to the required predual $L^{p'}$, including $L^1$ at the endpoint. Along the subsequence this converges to $\int(k*f)g\,dm$. Comparing limits gives $Uf=k*f$ as distributions and hence as $L^p$ functions. This constructs the kernel directly, without assuming a distributional representation theorem.
