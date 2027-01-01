# 16.4.7(1)(c) (estimate (16.4.20))

**Label:** 16.4.7(1)(c) (estimate (16.4.20))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L346)

For $m\geq1$ put $h=2^{-m}$. At a non-stopping point the approximation error at level $m$ is strictly less than $h$, and at an included stopping point it is zero. The same argument at level $m-1$ gives error strictly less than $2h$. Thus $|\phi_m(n)-\phi_{m-1}(n)|<3h$. Both approximants take values in $h\mathbb Z$, so their difference has absolute value at most $2h$. Plancherel and testing on characters give $\|\psi_m\|_{2,2}=\|\psi_m\|_\infty\leq2\cdot2^{-m}$.

The numerical bound for $m=0$ would require a normalization of $\phi$ that is not stated. For example a single spike of height ten gives $\|\phi_0\|_\infty=10$. The proof only needs a fixed finite bound for that initial term, which follows from (16.4.14). Alternatively the triangle inequality alone gives $3\cdot2^{-m}$ for all $m\geq1$, also sufficient.
