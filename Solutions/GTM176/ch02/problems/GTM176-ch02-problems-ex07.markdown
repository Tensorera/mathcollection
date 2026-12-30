# GTM176 · Problem 2-7

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

Write $\mathrm M=\mathrm M(n\times k,\mathbb R)$. The tangent spaces of vector spaces are identified with the spaces.

**(a)** $V_k(\mathbb R^n)=\lbrace A\in\mathrm M:A^TA=I_k\rbrace =\Phi^{-1}(I_k)$, where $\Phi(A)=A^TA$ takes values in the space $\mathrm S(k)$ of symmetric $k\times k$ matrices. $d\Phi_A(B)=A^TB+B^TA$. For $A\in\Phi^{-1}(I_k)$ and $C\in\mathrm S(k)$ take $B=\frac12AC$: $d\Phi_A(B)=\frac12(C+C^T)=C$. So $I_k$ is a regular value of $\Phi:\mathrm M\to\mathrm S(k)$, and $V_k(\mathbb R^n)$ is an embedded submanifold of dimension $nk-\frac{k(k+1)}2=\frac{k(2n-k-1)}2$.

**(b)** *Surjective:* every $k$-dimensional subspace has an orthonormal basis. *Smooth submersion:* let $V^0_k\subseteq\mathrm M$ be the open set of matrices of rank $k$ and $\Pi:V_k^0\to G_k(\mathbb R^n)$ the map taking $A$ to its column space. Let $A_0=(e_1\dots e_k)$ and $S_0=\Pi(A_0)$. The map $\mathrm{GL}(n)\to V_k^0$, $T\mapsto TA_0$, is a surjective smooth submersion (it takes $T$ to its first $k$ columns), and $\mathrm{GL}(n)\to G_k(\mathbb R^n)$, $T\mapsto T\cdot S_0$, is a smooth submersion, being the orbit map of a smooth transitive action. The second is $\Pi$ composed with the first. So $\Pi$ is smooth, and it is a submersion. Let $\rho:V_k^0\to V_k(\mathbb R^n)$, $\rho(A)=A(A^TA)^{-1/2}$; it is smooth, it does not change the column space, and $\rho(A)=A$ for $A\in V_k(\mathbb R^n)$. So $\Pi=\pi\circ\rho$, with $\pi=\Pi|_ {V_k(\mathbb R^n)}$ smooth. At $A\in V_k(\mathbb R^n)$, $d\Pi_A=d\pi_A\circ d\rho_A$ is surjective, so $d\pi_A$ is surjective.

**(c)** $O(k)$ acts on $\mathrm M$ on the right, $A\mapsto AQ$. It preserves $V_k(\mathbb R^n)$: $(AQ)^TAQ=Q^TQ=I$.
- *Isometric:* the Euclidean inner product on $\mathrm M$ is $\langle A,B\rangle=\mathop{\mathrm{tr}}(A^TB)$, and $\mathop{\mathrm{tr}}((AQ)^TBQ)=\mathop{\mathrm{tr}}(Q^TA^TBQ)=\mathop{\mathrm{tr}}(A^TB)$. The map $A\mapsto AQ$ is linear, equal to its differential, so it is an isometry of $\mathrm M$, and it restricts to an isometry of $V_k(\mathbb R^n)$.
- *Vertical:* the columns of $AQ$ span the same subspace as those of $A$.
- *Transitive on fibers:* if $A,B\in V_k(\mathbb R^n)$ have the same column space, then $B=AQ$ with a $k\times k$ matrix $Q=A^TB$, and $I=B^TB=Q^TA^TAQ=Q^TQ$, so $Q\in O(k)$.

By Theorem 2.28 there is a unique metric on $G_k(\mathbb R^n)$ such that $\pi$ is a Riemannian submersion. $\blacksquare$
