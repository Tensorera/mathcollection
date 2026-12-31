# 2.3 Countability and metric spaces. — completion

**Label:** 2.3 Countability and metric spaces. — completion

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch01-s02-2-topological-spaces.tex#L246)

**Status:** Solved

For Cauchy sequences $x,y$ in $X$, the inequality $|d(x_n,y_n)-d(x_m,y_m)|\le d(x_n,x_m)+d(y_n,y_m)$ gives a finite real limit $\rho(x,y)$ of the distances. Symmetry, nonnegativity, zero diagonal and the triangle inequality pass to the limit. Hence zero distance is an equivalence relation. The triangle inequality in both directions bounds the change of $\rho$ under replacement of representatives by the sum of their replacement distances, which is zero. The induced distance on classes is therefore a metric.

The map $i$ taking a point to its constant sequence preserves distance. For $z=[x]$, $\rho(i(x_n),z)=\lim_m d(x_n,x_m)\to0$ by the Cauchy property, proving density. If $(z_n)$ is Cauchy in the quotient, choose $u_n\in X$ with $\rho(i(u_n),z_n)<1/n$. Then $u_n$ is Cauchy by the triangle inequality and isometry. For $z=[u]$, density in the explicit form just proved gives $i(u_n)\to z$, whence $z_n\to z$. This proves completeness. A complete subspace containing $i(X)$ is closed and therefore equals the whole quotient, proving minimality.
