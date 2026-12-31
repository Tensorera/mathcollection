# Example 2.10, parameter verification

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch02-s06-regular-local-rings.tex#L44)

**Label:** Example 2.10, parameter verification

**Status:** Solved

Let $S=k[X_1,\ldots,X_N]_{(X_1,\ldots,X_N)}$, $M=(X_1,\ldots,X_N)S$, and $R=S/\mathfrak pS$. At the rational closed point the local dimension is $n=\dim V$. Regularity gives $\dim_k\mathfrak m/\mathfrak m^2=n$. The map $M/M^2\to\mathfrak m/\mathfrak m^2$ has kernel $(\mathfrak pS+M^2)/M^2$ of dimension $N-n$. This kernel is spanned by linear parts of polynomials of $\mathfrak p$, since denominators invertible at zero only multiply a linear part by a nonzero scalar. Choose $N-n$ such polynomials whose linear parts form a basis. Their coefficient matrix is the matrix of partial derivatives at zero, and some maximal minor is nonzero. Renumber the variables to put this minor first. The remaining $n$ coordinate classes then form a basis of the quotient cotangent space. Nakayama's lemma shows that they generate $\mathfrak m$, so they are a regular system of parameters.
