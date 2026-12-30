# GTM176 · Exercise A.9

- **Statement:** [ch12-s10-smooth-manifolds-and-smooth-maps.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s10-smooth-manifolds-and-smooth-maps.tex)
- **Status:** Solved

Let $\mathcal A$ be a smooth atlas and $\overline{\mathcal A}$ the set of all charts that are smoothly compatible with every chart of $\mathcal A$.

*$\overline{\mathcal A}$ is a smooth atlas.* It contains $\mathcal A$, so its domains cover $M$. Let $(U,\varphi),(V,\psi)\in\overline{\mathcal A}$ and $x=\varphi(p)$, $p\in U\cap V$. Choose $(W,\theta)\in\mathcal A$ with $p\in W$. On the neighborhood $\varphi(U\cap V\cap W)$ of $x$, $\psi\circ\varphi^{-1}=(\psi\circ\theta^{-1})\circ(\theta\circ\varphi^{-1})$ is smooth. So $\psi\circ\varphi^{-1}$ is smooth, and by symmetry $\varphi\circ\psi^{-1}$ also.

*Maximal and unique.* A chart compatible with all charts of $\overline{\mathcal A}$ is compatible with those of $\mathcal A$, so it is in $\overline{\mathcal A}$: $\overline{\mathcal A}$ is maximal. If $\mathcal B\supseteq\mathcal A$ is a maximal smooth atlas, each of its charts is compatible with those of $\mathcal A$, so $\mathcal B\subseteq\overline{\mathcal A}$, and by maximality $\mathcal B=\overline{\mathcal A}$.

*Two atlases.* If $\mathcal A_1,\mathcal A_2$ determine the same smooth structure $\overline{\mathcal A_1}=\overline{\mathcal A_2}$, then $\mathcal A_1\cup\mathcal A_2$ is a subset of it covering $M$, hence a smooth atlas. Conversely if $\mathcal A_1\cup\mathcal A_2$ is a smooth atlas, it is contained in a unique maximal smooth atlas $\mathcal B$, which contains $\mathcal A_1$ and $\mathcal A_2$; so $\overline{\mathcal A_1}=\mathcal B=\overline{\mathcal A_2}$. $\blacksquare$
