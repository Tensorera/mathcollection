# Theorem 10.2 (Multiplicative Ergodic Theorem)

**Label:** Theorem 10.2 (Multiplicative Ergodic Theorem)

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s02-the-subadditive-ergodic-theorem-and-the-multiplicative-ergodic-theorem.tex#L106-L126)

Write $A_n(x)=A(T^{n-1}x)\cdots A(x)$. The base space denoted by $\lambda$ in the first line is $X$, the vector in (d) is $v$, and the hatted and unhatted exponents denote the same numbers.

For $1\leq j\leq k$ the exterior-power products satisfy $\log^+\|\bigwedge^j A(x)\|\leq j\log^+\|A(x)\|$ in Euclidean operator norms. Corollary 10.1.1 gives invariant almost-everywhere limits $b_j$ of $n^{-1}\log\|\bigwedge^j A_n\|$. Since this norm is the product of the largest $j$ singular values, successive differences $b_j-b_{j-1}$ with $b_0=0$ give the decreasing singular-value exponents until the first infinite negative value. All subsequent singular-value exponents are then $-\infty$ by ordering and the finite upper growth bound. These exponents are measurable and invariant. Grouping equal values gives (a), (b) and the measurability assertion (e), as candidates for the vector-growth exponents.

The additional substantive step in the multiplicative ergodic theorem is to pass from singular-value rates to a filtration giving simultaneous limits for every vector. Given that step, the spaces can be characterized intrinsically by $V^{(i)}(x)=\{v:\limsup_n n^{-1}\log\|A_n(x)v\|\leq\lambda^{(i)}(x)\}$. They are linear by the triangle inequality, which also makes them nested. The cocycle identity $A_n(Tx)A(x)v=A_{n+1}(x)v$ gives (f). The layer of vectors in $V^{(i)}\setminus V^{(i-1)}$ has exactly the indicated rate by the filtration conclusion, giving (c) and (d). A countable forward intersection of full-measure sets ensures $TB\subset B$.

The construction and convergence of the required slow subspaces for a general possibly singular measurable cocycle are not proved here. Singular-value limits alone do not establish that step.
