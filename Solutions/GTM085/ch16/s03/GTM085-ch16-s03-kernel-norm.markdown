# 16.3.8(1) (the kernel norm estimate)

**Label:** 16.3.8(1) (the kernel norm estimate)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L264)

Fix $N$ and put $K=D_N*A$, a polynomial. For $\varepsilon>0$ the continuous function $f_\varepsilon(y)=\overline{K(-y)}/(|K(-y)|+\varepsilon)$ has supremum norm at most one. The assumed bound therefore gives

$$\int\frac{|K(x)|^2}{|K(x)|+\varepsilon}\,dm(x)=(K*f_\varepsilon)(0)\leq m.$$

The integrand increases to $|K|$ as $\varepsilon\downarrow0$. Monotone convergence gives $\|K\|_1\leq m$. Since the bound is independent of $N$, taking the supremum proves the claimed estimate.
