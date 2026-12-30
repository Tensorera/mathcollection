# GTM176 · Problem 11-6

- **Statement:** [ch11-s03-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch11-s03-ex01-problems.tex)
- **Status:** Solved

Let $\gamma:[0,b]\to M$ be a unit-speed geodesic with $\gamma'(0)=N_p$. The principal curvatures of $P$ with respect to $-\gamma'(0)$ are $\ge\lambda$ and the sectional curvatures are $\le c=-\lambda^2$. The solution of (11.35) is $u(t)=e^{\lambda t}$: $u''=\lambda^2u=-cu$, $u(0)=1$, $u'(0)=\lambda$. It is positive for all $t$.

Suppose $\gamma(b)$ is a focal point along $\gamma$: there is a nontrivial transverse Jacobi field $J$ with $J(b)=0$. $J(0)\in T_pP\perp\gamma'(0)$ and $J(b)=0$, so $J$ is orthogonal to $\gamma'$ at two points and is normal (Proposition 10.7). By Problem 11-5(a) $|J(b)|\ge e^{\lambda b}|J(0)|$. So $J(0)=0$, and by Problem 10-14(b) $D_tJ(0)=-W(J(0))=0$, so $J=0$, a contradiction. $\blacksquare$
