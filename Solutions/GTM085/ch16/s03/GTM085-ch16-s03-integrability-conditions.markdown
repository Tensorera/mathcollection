# 16.3.8 Remark (1)

**Label:** 16.3.8 Remark (1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L296)

For $1<p<\infty$, the uniform $L^p$ partial-sum theorem gives $\sup_N\|s_N\mu\|_1\leq\sup_N\|s_N\mu\|_p\leq C_p\|\mu\|_p$ on normalized Haar measure. For bounded $\mu$, use $p=2$. The $L\log L$ partial-sum estimate of 12.10.2 likewise bounds $\sup_N\|s_N\mu\|_1$ when $\int|\mu|\log^+|\mu|\,dm<\infty$ and $\mu\in L^1$.

For general $L^1$ inputs the operator norm of $s_N$ on $L^1$ equals $\|D_N\|_1$. The upper bound is Young's inequality and the lower bound follows by applying $s_N$ to Fejér kernels converging to the identity. These norms grow like $\log(N+2)$, by integrating $|\sin((N+1/2)x)/\sin(x/2)|$ over successive half-periods. Uniform boundedness therefore supplies a single $\mu\in L^1$ with $\sup_N\|s_N\mu\|_1=\infty$.
