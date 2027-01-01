# 37.1. Covariances. Specialization to stationary covariances.

**Label:** 37.1. Covariances. Specialization to stationary covariances.

[Source](../../../../ConvertedLatex%28EN%29/GTM046/chapters/ch11-s37-second-order-random-functions.tex#L100-L136)

**Status:** Solved

For a stationary covariance write $\Gamma(t,t')=f(t-t')$. Its criterion is that every finite matrix $[f(t_j-t_k)]$ be positive semidefinite. Sums preserve this by addition of quadratic forms. Products preserve it because if the two matrices are Gram matrices of vectors $u_j$ and $v_j$, their entrywise product is the Gram matrix of $u_j\otimes v_j$. Pointwise finite limits preserve each finite quadratic inequality. Each of these operations retains dependence on the difference alone.

**1.** Complex conjugation preserves positive semidefiniteness, by conjugating the coefficients of a quadratic form. Consequently $\Re f=(f+\bar f)/2$ is positive definite in the non-strict sense, as are $\Re(f^m)$ for every positive integer $m$. In particular $\Re(f^2)=(\Re f)^2-(\Im f)^2$.

**2.** Nonnegative constants give positive semidefinite constant matrices. Therefore polynomials in such functions with nonnegative coefficients and their finite pointwise limits are admissible. For instance $1/(1-f(h))$ is admissible when $|f(h)|<1$ everywhere by its geometric series. The example $1/(1-tt')$ in the source itself depends on two coordinates and is generally nonstationary.

**3.** For a positive Stieltjes measure $dF(s)$ and finite entrywise integrals, $h\mapsto\int f_s(h)\,dF(s)$ is positive definite because every finite quadratic form is an integral of nonnegative forms. Measurability follows from the assumed continuity in $s$.

**4.** Write $L_h f(x)=2f(x)-f(x+h)-f(x-h)$. The covariance of $X(t+h)-X(t)$ at lag $x$ is $L_hf(x)$ by expanding the product. Iteration yields $L_h^nf$ for the $n$th forward difference. In particular $L_h^nf(0)\ge0$. If $f$ is $2n$ times differentiable, the difference quotient $h^{-2n}L_h^nf(x)$ tends to $(-1)^nf^{(2n)}(x)$ by Taylor expansion. Hence this derivative with its indicated sign is positive definite by closure and is the covariance of the mean-square derivative whenever that derivative exists.
