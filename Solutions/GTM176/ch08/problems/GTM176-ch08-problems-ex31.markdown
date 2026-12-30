# GTM176 · Problem 8-31

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

Use the hyperboloid model $\mathbb H^n(R)\subseteq\mathbb R^{n,1}$. The $k$ points span a linear subspace of $\mathbb R^{n,1}$ of dimension at most $k\le n$; let $\Pi$ be a $k$-dimensional linear subspace containing them. $\Pi$ contains a point $p_1\in\mathbb H^n(R)$, a timelike vector, so $\overline q|_ \Pi$ is nondegenerate of signature $(k-1,1)$ ($\Pi=\mathbb Rp_1\oplus(p_1^\perp\cap\Pi)$ and $\overline q$ is positive definite on $p_1^\perp$).

Choose an orthonormal basis of $\Pi$ with the last vector $p_1/R$, and extend it to an orthonormal basis of $\mathbb R^{n,1}$. The linear map taking the standard basis to it (up to order) is in $O^+(n,1)$, and it takes $\mathbb R^{k-1,1}\cap\mathbb H^n(R)=\mathbb H^{k-1}(R)$ onto $P=\Pi\cap\mathbb H^n(R)$. So $P$ is an embedded $(k-1)$-dimensional submanifold containing the given points and isometric to $\mathbb H^{k-1}(R)$ (for $k=2$ this is a geodesic, isometric to $\mathbb R$).

*Totally geodesic:* the geodesic of $\mathbb H^n(R)$ with initial point $p\in P$ and velocity $v\in T_pP\subseteq\Pi$ is $\cosh(at)p+\sinh(at)\widehat v$ (proof of Proposition 5.28), which stays in $\Pi$. So geodesics of $\mathbb H^n(R)$ tangent to $P$ at one point stay in $P$, and $P$ is totally geodesic. $\blacksquare$
