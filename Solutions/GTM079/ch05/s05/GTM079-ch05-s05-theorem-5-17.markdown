# Theorem 5.17

**Label:** Theorem 5.17

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-remarks.tex#L10-L80)

(i) Surjectivity gives $\|f\circ T\|_\infty=\|f\|_\infty$. Since $f\ne0$ and $f\circ T=\lambda f$, this forces $|\lambda|=1$. Thus $|f|$ is continuous and invariant, and Theorem 5.14 makes it a positive constant.

(ii) Eigenfunctions $f,g$ with the same eigenvalue never vanish by (i). Their quotient is continuous and invariant. It is constant by Theorem 5.14, giving $f=cg$.

(iii) Suppose $\sum_{j=1}^k a_jf_j=0$ with distinct eigenvalues $\lambda_j$. Apply $U_T^r$ for $0\le r<k$ and evaluate at any $x$. The unknowns $a_jf_j(x)$ satisfy the homogeneous system with matrix $(\lambda_j^r)_{r,j}$. Its Vandermonde determinant is nonzero, so every unknown vanishes. By (i) this implies each $a_j=0$.

(iv) The constant function supplies eigenvalue $1$, products supply products of eigenvalues, and conjugation supplies inverses. Nonvanishing ensures the products are eigenfunctions. Choose one unit-modulus eigenfunction for each eigenvalue. For two different eigenvalues their quotient $h$ has eigenvalue $\tau\ne1$. Fix $x$ and observe that $N^{-1}\sum_{j=0}^{N-1}\tau^jh(x)\to0$ by the geometric sum formula. Some term therefore has real part below $1/2$, so $|h(T^jx)-1|>1$. The two chosen functions are consequently separated by more than $1$ in the uniform norm. A separable metric space admits only countably many points separated by that fixed distance, since disjoint balls of radius $1/3$ each contain a distinct member of a countable dense set. Compact metrizability makes $C(X)$ separable. This proves countability.
