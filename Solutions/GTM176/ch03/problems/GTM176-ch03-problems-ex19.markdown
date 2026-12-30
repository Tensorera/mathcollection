# GTM176 · Problem 3-19

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

Let $p:\mathbb S^{2n+1}\to\mathbb{CP}^n$ be the Riemannian submersion of Example 2.30; the metric on $\mathbb{CP}^n$ is defined by it, and the fibers are the orbits of $\mathbb S^1$ acting by scalar multiplication.

**$U(n+1)$ acts by isometries.** $A\in U(n+1)$ is an isometry of $\mathbb S^{2n+1}$ commuting with the $\mathbb S^1$-action. So it descends to a diffeomorphism $\overline A$ of $\mathbb{CP}^n$ with $\overline A\circ p=p\circ A$. $dA$ maps vertical spaces to vertical spaces and, being an isometry, horizontal to horizontal spaces. For $v\in T_{p(z)}\mathbb{CP}^n$ with horizontal lift $\widetilde v$, $dA\widetilde v$ is the horizontal lift of $d\overline A(v)$, so $|d\overline A(v)|=|dA\widetilde v|=|\widetilde v|=|v|$.

**Homogeneous.** $U(n+1)$ is transitive on $\mathbb S^{2n+1}$ (complete a unit vector to a unitary basis), hence on $\mathbb{CP}^n$.

**Isotropic.** Let $z_0=(1,0,\dots,0)$, $q_0=p(z_0)$. The vertical space at $z_0$ is spanned by $iz_0$, so $H_{z_0}=\lbrace (0,\zeta):\zeta\in\mathbb C^n\rbrace$. The matrices $\begin{pmatrix}1&0\cr 0&B\end{pmatrix}$, $B\in U(n)$, fix $z_0$ and act on $H_{z_0}$ by $\zeta\mapsto B\zeta$, transitively on unit vectors. As $dp:H_{z_0}\to T_{q_0}\mathbb{CP}^n$ is a linear isometry commuting with these actions, $\mathbb{CP}^n$ is isotropic at $q_0$, and by Problem 3-3(a) isotropic everywhere.

**Symmetric.** The matrix $\mathop{\mathrm{diag}}(1,-1,\dots,-1)\in U(n+1)$ fixes $z_0$ and acts on $H_{z_0}$ as $-\mathrm{Id}$. So it induces an isometry of $\mathbb{CP}^n$ fixing $q_0$ with differential $-\mathrm{Id}$, a point reflection. By Lemma 3.23, a connected homogeneous manifold with a point reflection at one point is symmetric. $\blacksquare$
