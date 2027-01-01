# Chapter IV, §4, embedded question on the zeros of the normalized logarithm

**Label:** Chapter IV, §4, embedded question on the zeros of the normalized logarithm

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch04-s04-newton-polygons-for-power-series.tex#L44) · [Cyclotomic valuations](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s04-ex01-exercises.tex#L41)

**Status:** Solved

The function $f(X)=-\log_p(1-X)/X$ has constant coefficient one, so zero is not a root. For $0<|x|_p<1$, put $u=1-x$. If $f(x)=0$, then $\log_p u=0$. Define $u_j=u^{p^j}$ and $t_j=v_p(u_j-1)$, taking $t_j=+\infty$ when $u_j=1$.

The binomial theorem gives $t_{j+1}\ge\min(t_j+1,pt_j)$ for $t_j>0$. Starting from $t_0>0$, this tends to infinity unless some $u_j$ already equals one. Indeed below $1/(p-1)$ the lower bound multiplies by $p$, and thereafter it increases by at least one. For large $j$, $u_j$ is therefore in the disc where logarithm and exponential are inverse. Since $\log_p u_j=p^j\log_p u=0$, we get $u_j=1$.

Thus $u$ is a nontrivial root of unity of $p$-power order. Conversely every such root $\zeta$ has $|1-\zeta|_p<1$ and $\log_p\zeta=0$, giving the root $x=1-\zeta$. These are all the roots. They are simple because the derivative of $-\log_p(1-X)$ is $1/(1-X)$ and $x\ne0$ at each root.
