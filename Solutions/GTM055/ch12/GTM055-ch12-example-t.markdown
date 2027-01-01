# Chapter 12 · Example T.

**Label:** Example T.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L757)

**Status:** Solved

Let $W=\{\delta_n:n\ge0\}$. The eigenvector equation is $(\lambda-\delta_n)x_n=0$ in every coordinate. A nonzero solution requires $\lambda=\delta_n$ at a nonzero coordinate, and every such value has eigenvector $e_n$. Hence $\sigma_0(M_d)=W$.

If $\lambda\notin\overline W$, then $c=\inf_n|\lambda-\delta_n|>0$. The bounded multiplier with coordinates $1/(\lambda-\delta_n)$ has norm $1/c$ and its product in either order with $\lambda I-M_d$ is the identity. Thus it is the resolvent. If $\lambda\in\overline W\setminus W$, choose indices $n_j$ with $|\lambda-\delta_{n_j}|\to0$. Then $\|(\lambda I-M_d)e_{n_j}\|_p\to0$ although each input has norm one. A bounded inverse would prevent this, so $\lambda$ belongs to the spectrum. Therefore $\sigma(M_d)=\overline W$ for all the stated exponents. For example $\delta_n=1/(n+1)$ gives zero in the spectrum but outside the point spectrum.
