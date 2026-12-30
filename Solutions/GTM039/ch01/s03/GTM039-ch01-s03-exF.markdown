# GTM039 · 1.3.F

- **Statement:** [ch01-s03-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s03-ex01-exercises.tex)
- **Status:** Solved

*Preliminary.* If $\pi$ is nondegenerate, then $\xi\in[\pi(A)\xi]$ for each $\xi$. Let $\mathcal M=[\pi(A)\xi]$ and write $\xi=\eta+\zeta$, $\eta\in\mathcal M$, $\zeta\perp\mathcal M$. $\mathcal M$ and $\mathcal M^\perp$ are invariant. So $\pi(x)\zeta=\pi(x)\xi-\pi(x)\eta$ is in $\mathcal M\cap\mathcal M^\perp=0$ for all $x$, and as $\pi(A)$ has trivial null space, $\zeta=0$.

*Nondegenerate implies decomposition.* By Zorn's lemma there is a maximal family $(\mathcal M_i)$ of pairwise orthogonal nonzero cyclic invariant subspaces. Let $\mathcal N$ be the orthogonal complement of $\sum\oplus\mathcal M_i$, an invariant subspace. If $\mathcal N\ne0$, take $0\ne\xi\in\mathcal N$. Then $[\pi(A)\xi]\subseteq\mathcal N$ is a cyclic invariant subspace. It contains $\xi$ by the preliminary remark, so it is nonzero. (It is cyclic with the vector $\xi$ in it.) This contradicts maximality. So $\mathcal H=\sum\oplus\mathcal M_i$.

*Decomposition implies nondegenerate.* Let $\mathcal H=\sum\oplus\mathcal M_i$ with $\mathcal M_i=[\pi(A)\xi_i]$. Then $\mathcal M_i\subseteq[\pi(A)\mathcal H]$ for all $i$, so $[\pi(A)\mathcal H]=\mathcal H$. If $\pi(x)\zeta=0$ for all $x$, then $(\zeta,\pi(x)\eta)=(\pi(x^\ast )\zeta,\eta)=0$ for all $x,\eta$, so $\zeta=0$. $\blacksquare$
