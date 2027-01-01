# 13.9.2(2) (convergence of (13.9.29))

**Label:** 13.9.2(2) (convergence of (13.9.29))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s09-application-to-conjugate-functions.tex#L445-L464)

Use normalized Haar measure and suppose $\|f\|_\infty\leq1$. Monotone convergence applied to the positive exponential series gives $\int e^{\lambda|\tilde f|}\,dm=1+\sum_{k\geq1}\lambda^k\|\tilde f\|_k^k/k!$. The constant term is interpreted as one, without invoking an $L^0$ norm.

The first-order contribution is at most $\lambda$ by $\|\tilde f\|_1\leq\|\tilde f\|_2\leq\|f\|_2\leq1$. For integers $k\geq2$, (13.9.28) gives $\|\tilde f\|_k\leq Bk$. The bound $k!\geq(k/e)^k$ follows by comparing $\sum_{j=1}^k\log j$ with $\int_1^k\log t\,dt$. Thus the $k$th summand is bounded by $(eB\lambda)^k$. For $0<\lambda<(eB)^{-1}$ the integral is at most $1+\lambda+(eB\lambda)^2/(1-eB\lambda)$, finite uniformly over the indicated unit ball.
