# Theorem 8.14

**Label:** Theorem 8.14

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s04-entropy-of-affine-transformations.tex#L226-L332)

The real vector space convention is used in the proof. Write $V=E_+\oplus E_0$ for the real generalized spectral subspaces corresponding to eigenvalues of modulus greater than one and at most one, respectively. Complex conjugate eigenvalues are counted separately with algebraic multiplicity. Use a maximum norm on the direct sum, which is legitimate by Lemma 8.13. Let $A_+$ denote the restriction to $E_+$.

For the lower bound, an initial vector in the radius-$r$ orbit ball must have its expanding component in $A_+^{-(n-1)}B_+(r)$ and its other component in $B_0(r)$. Therefore the ball's volume is at most $C_r|\det A_+|^{-(n-1)}$. Lemma 8.13 gives $h(A)\geq\log|\det A_+|$, with the empty determinant interpreted as one.

For the upper bound split $V$ further into real invariant subspaces $V_i$ of dimensions $p_i$ on each of which all eigenvalue moduli equal $\tau_i$. Fix $\eta>0$. On $V_i$ define

$$|x|_i'=\sum_{j=0}^{\infty}\frac{\|A_i^jx\|_i}{(\tau_i+\eta)^j}.$$

The spectral radius formula, or the polynomial times exponential bounds for Jordan blocks, gives convergence in operator norm. The zeroth term guarantees positive definiteness. Reindexing gives $|A_ix|_i'\leq(\tau_i+\eta)|x|_i'$. Thus the radius-$r$ orbit ball contains the product of balls of radii $r\max(1,\tau_i+\eta)^{-(n-1)}$ in these norms. The maximum with one is necessary when a block contracts. By volume scaling and Lemma 8.13,

$$h(A)\leq\sum_i p_i\log\max(1,\tau_i+\eta).$$

Letting $\eta\downarrow0$ gives the required upper bound, equal to $\log|\det A_+|=\sum_{|\lambda_j|>1}\log|\lambda_j|$. The dotted eigenvalue in the statement and the finite-looking upper limit in the norm series are transcription defects.
