# Proposition 3.13

**Label:** Proposition 3.13

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L425) · [Local definition](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L171)

In the usual manifold calculus, with smooth kernel off the diagonal, choose a finite subordinate partition $\rho_j$ and compactly supported chart cutoffs $\chi_j$ equal to one near $\operatorname{supp}\rho_j$. Decompose $L=\sum_j\chi_jL\rho_j+\sum_j(1-\chi_j)L\rho_j$. Each first summand has a compactly localized canonical representation. Theorem 3.4 and boundedness of chart changes and cutoffs give a bound $W^s\to W^{s-m}$. The second summands have smooth kernels because their input and output supports avoid the diagonal. Compactness makes these smoothing operators bounded between any two Sobolev orders. Summing finitely many bounds proves the assertion.

There is a defect in the literal local definition if no condition on distinct components or off-diagonal action is imposed and coordinate charts are understood to be connected. On a disjoint union of two compact manifolds, a linear map from smooth functions on the first component to smooth functions on the second, zero on the second input component, has zero restriction from each connected chart to itself. It therefore passes those local tests. For example send $u$ to a fixed nonzero smooth function on the second component times the value at a point of the first. On a positive-dimensional first component this is unbounded on $L^2$, as shrinking bumps of fixed point value have norms tending to zero. The local tests alone then fail to prove even the order-zero claim. If tests include disconnected coordinate domains joining arbitrary pairs of points, the local representations supply smoothness off the diagonal by Proposition 3.11, and the first argument applies. The source does not explicitly resolve this convention.
