# GTM176 · Problem 3-20

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** the metric on $\mathrm G_k(\mathbb R^n)$ is homogeneous and symmetric, but isotropic only for $k=1$ and $k=n-1$; for $2\le k\le n-2$ it is not isotropic

Write $V=V_k(\mathbb R^n)$, $\pi:V\to G=G_k(\mathbb R^n)$. The vertical space at $A\in V$ is $\lbrace A\Omega:\Omega^T=-\Omega\rbrace$, and the horizontal space is $H_A=\lbrace B\in\mathrm M(n\times k):A^TB=0\rbrace$: indeed $A^TB+B^TA=0$ for tangent $B$, so $A^TB$ is skew, and $\mathop{\mathrm{tr}}((A\Omega)^TB)=\mathop{\mathrm{tr}}(\Omega^TA^TB)=0$ for all skew $\Omega$ means that the skew matrix $A^TB$ is $0$.

**Homogeneous.** $O(n)$ acts on $\mathrm M(n\times k)$ by left multiplication, isometrically ($\mathop{\mathrm{tr}}((QA)^TQB)=\mathop{\mathrm{tr}}(A^TB)$), preserves $V$ and commutes with the right action of $O(k)$. As in Problem 3-19 it induces isometries of $G$, namely $S\mapsto Q(S)$. This action is transitive.

**Symmetric.** Let $S_0=\mathop{\mathrm{span}}(e_1,\dots,e_k)$, $A_0=\binom{I_k}0$; $H_{A_0}=\big\lbrace \binom0C:C\in\mathrm M((n-k)\times k)\big\rbrace \cong T_{S_0}G$. The matrix $\mathop{\mathrm{diag}}(I_k,-I_{n-k})\in O(n)$ fixes $A_0$ and acts on $H_{A_0}$ as $-1$. So it induces a point reflection at $S_0$. $G$ is connected, so by Lemma 3.23 it is symmetric.

**The case $k=1$ or $n-1$.** For $k=1$, $V_1(\mathbb R^n)=\mathbb S^{n-1}$ with the round metric and $G_1(\mathbb R^n)=\mathbb{RP}^{n-1}$ with the metric of Example 2.34, which is frame-homogeneous (Problem 3-2), hence isotropic. For $k=n-1$: the isometries $\begin{pmatrix}P&0\cr 0&\pm1\end{pmatrix}$, $P\in O(n-1)$, fix $S_0$ and act on $T_{S_0}G=\lbrace C\in\mathrm M(1\times(n-1))\rbrace$ by $C\mapsto\pm CP^{-1}$, transitively on unit vectors. So it is isotropic.

**The case $2\le k\le n-2$: not isotropic.** We use results of Chapter 5. Give $O(n)$ the bi-invariant metric $\langle X,Y\rangle=\frac12\mathop{\mathrm{tr}}(X^TY)$ and let $\Pi:O(n)\to G$, $\Pi(Q)=Q(S_0)$. $\Pi$ is a Riemannian submersion: at $I$ the vertical space is $\mathfrak o(k)\times\mathfrak o(n-k)$, the horizontal space consists of $X_C=\begin{pmatrix}0&-C^T\cr C&0\end{pmatrix}$ with $|X_C|^2=\mathop{\mathrm{tr}}(C^TC)$, and $d\Pi(X_C)$ corresponds to $C\in T_{S_0}G$, of the same length; the general point follows by left translations. The curve $t\mapsto\exp(tX_C)$ is a geodesic of $O(n)$ (Problem 5-8); its velocity is the left translate of $X_C$, so it is horizontal. A horizontal geodesic of $O(n)$ projects to a geodesic of $G$ (for a horizontal curve $\widetilde\gamma$ over $\gamma$, $D_t\gamma'=d\Pi(\widetilde D_t\widetilde\gamma')$ by Problem 5-6). So $\gamma_C(t)=\exp(tX_C)(S_0)$ is the geodesic with initial velocity $C$.

Let $f_1,\dots,f_{n-k}$ be the vectors $e_{k+1},\dots,e_n$. For $C$ with $Ce_1=\lambda f_1$, $Ce_2=\mu f_2$, $Ce_j=0$ for $j\gt 2$,

```math
\gamma_C(t)=\mathop{\mathrm{span}}(\cos\lambda t\,e_1+\sin\lambda t\,f_1,\ \cos\mu t\,e_2+\sin\mu t\,f_2,\ e_3,\dots,e_k).
```

$|C|^2=\lambda^2+\mu^2$. For $(\lambda,\mu)=(1,0)$ this unit-speed geodesic is periodic, with $\gamma_C(\pi)=S_0$. For a unit vector with $\lambda/\mu$ irrational it never returns to $S_0$: that would require $\lambda t,\mu t\in\pi\mathbb Z$, $t\neq0$. An isometry fixing $S_0$ takes geodesics to geodesics, so it cannot take the first velocity vector to the second. So $G$ is not isotropic at $S_0$. $\blacksquare$
