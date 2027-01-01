# 15.7.3 (continuous interpolation criterion)

**Label:** 15.7.3 (continuous interpolation criterion)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s07-dual-aspects-helson-sets.tex#L30-L32)

For closed $E$, define $R:\ell^1(\mathbb Z)\to C(E)$ by $Ra(x)=\sum_na_ne^{-inx}$. The series converges uniformly and $\|R\|\leq1$. Identifying $C(E)'$ with the finite measures supported on $E$, the adjoint satisfies $R'\mu=(\widehat\mu(n))_n$ under bilinear duality. Hence the Helson condition says exactly that $R'$ is bounded below in norm.

If $R$ is onto, the open mapping theorem gives a constant $K$ such that each continuous function of norm at most one is $Ra$ with $\|a\|_1\leq K$. Testing a measure against these functions gives $\|\mu\|\leq K\|R'\mu\|_\infty$.

Conversely, if $\|\mu\|\leq B\|R'\mu\|_\infty$, Hahn–Banach separation shows that the closure of $R$ of the radius-$B$ ball contains the unit ball of $C(E)$. Otherwise a separating measure would violate that inequality. Given $h\in C(E)$, approximate it by $Ra_1$ with $\|a_1\|_1\leq B\|h\|_\infty$ and residual at most half the initial norm. Repeat on the residuals. The $a_j$ are absolutely summable in $\ell^1$ and $R(\sum a_j)=h$. Thus $R$ is onto, proving $\mathbf A(E)=C(E)$.
