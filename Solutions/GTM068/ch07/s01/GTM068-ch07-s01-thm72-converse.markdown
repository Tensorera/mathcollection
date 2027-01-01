# Theorem 7.2, remaining proof

**Label:** Theorem 7.2, remaining proof

**Status:** Solved

[Statement](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s01-the-spectral-theorem-for-compact-operators-the-spaces-b-p-h-1-h-2.tex#L58) · [Details left to the reader](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s01-the-spectral-theorem-for-compact-operators-the-spaces-b-p-h-1-h-2.tex#L74)

In the forward construction, replacing a distinct nonzero eigenvalue by its finite multiplicity gives a finite or null sequence. Indeed, for every positive threshold only finitely many distinct eigenvalues exceed it in modulus, and each occurs finitely many times. The union of the indicated eigenspace bases is orthonormal. Reindexing preserves convergence because the squared norm of any omitted sum is bounded by the sum of the squared coefficients against the input vector times $\sup_j|\mu_j|^2$.

Conversely define $Q_jx=\langle f_j,x\rangle f_j$. The $Q_j$ are mutually orthogonal rank-one projections. For $T_N=\sum_{j\le N}\mu_jQ_j$, Bessel's inequality gives $\|T-T_N\|\le\sup_{j>N}|\mu_j|\to0$. Thus $T$ is compact. The identities $T_N^*T_N=T_NT_N^*=\sum_{j\le N}|\mu_j|^2Q_j$ pass to the limit, proving normality. Applying the series to $f_j$ gives $Tf_j=\mu_jf_j$. On the perpendicular complement of their closed span the operator vanishes. Real coefficients give self-adjointness, and every step of the construction for compact self-adjoint operators uses real eigenvalues and works over the real field as well.
