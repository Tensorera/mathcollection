# GTM176 · Exercise 2.67

- **Statement:** [ch02-s19-pseudo-riemannian-metrics.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s19-pseudo-riemannian-metrics.tex)
- **Status:** Solved

Let $\dim M=n$ and $p\in M$. By Proposition 2.63 (applied to a nondegenerate basis, which exists by Lemma 2.62), $T_pM$ has an orthonormal basis $(b_i)$. Let $(X_i)$ be a smooth local frame near $p$ with $X_i|_ p=b_i$ (e.g. constant combinations of coordinate fields). For $k=1,\dots,n$ the functions $D_k=\det(g(X_i,X_j))_ {i,j\le k}$ are smooth and equal to $\pm1$ at $p$, so there is a connected neighborhood $U$ on which none of them vanishes. By Lemma 2.56(c), at each point of $U$ the vectors $X_1,\dots,X_k$ span a nondegenerate subspace, i.e. $(X_1,\dots,X_n)$ is a nondegenerate frame.

Now apply the Gram–Schmidt algorithm of Proposition 2.63 at all points at once: inductively

```math
Z_k=X_k-\sum_{i<k}\frac{\langle X_k,E_i\rangle}{\langle E_i,E_i\rangle}E_i,\qquad E_k=\frac{Z_k}{|Z_k|},\quad|Z_k|=|\langle Z_k,Z_k\rangle|^{1/2}.
```

Here $\langle Z_k,Z_k\rangle\neq0$ on $U$: otherwise $Z_k\neq0$ would be orthogonal to $E_1,\dots,E_{k-1}$ and to itself, hence to $\mathop{\mathrm{span}}(X_1,\dots,X_k)$, which is nondegenerate. So $\langle Z_k,Z_k\rangle$ is a nowhere zero smooth function on $U$, its absolute value and the square root are smooth, and $E_k$ is smooth. By construction $(E_k)$ is orthonormal. $\blacksquare$
