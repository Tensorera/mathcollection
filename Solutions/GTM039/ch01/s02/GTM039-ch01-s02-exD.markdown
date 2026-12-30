# GTM039 · 1.2.D

- **Statement:** [ch01-s02-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s02-ex01-exercises.tex)
- **Status:** Solved

**a.** Write operators on $\mathcal H\oplus\mathcal H$ as matrices $X=(X_{ij})$, $X_{ij}\in\mathcal L(\mathcal H)$, and let $M_2(\mathcal R)$ be the set of those with all $X_{ij}\in\mathcal R$. It is an algebra by the rules for matrices, it contains the identity, and it is self-adjoint because $(X^\ast )_ {ij}=X_{ji}^\ast$. Let $X^{(n)}\in M_2(\mathcal R)$ be a net converging weakly to $X$. Applying $X^{(n)}$ to vectors with only the $j$-th component $\xi$, and taking the inner product with vectors having only the $i$-th component $\eta$, gives $(X^{(n)}_ {ij}\xi,\eta)\to(X_{ij}\xi,\eta)$. As $\mathcal R$ is weakly closed, $X_{ij}\in\mathcal R$. So $M_2(\mathcal R)$ is weakly closed, a von Neumann algebra.

**b.** Let $\mathcal A_s$ be the strong closure of $\mathcal A$ and $T\in\mathcal A_s$, $\Vert T\Vert \le1$. As $\mathcal A$ is convex, $\mathcal A_s$ is also its weak closure (Exercise 1.2.E(c)). The involution is weakly continuous, so $T^\ast \in\mathcal A_s$. Let

```math
X=\begin{pmatrix}0&T\\T^*&0\end{pmatrix}.
```

$X=X^\ast$, and $\Vert X\Vert =\Vert T\Vert \le1$. $X$ is in the strong closure of the self-adjoint algebra $M_2(\mathcal A)$: given finitely many vectors, choose $S,S'\in\mathcal A$ near to $T,T^\ast$ on the components. By Theorem 1.2.2 there is a net $X^{(n)}$ of self-adjoint elements of $M_2(\mathcal A)$ with $\Vert X^{(n)}\Vert \le1$ and $X^{(n)}\to X$ strongly. Let $T_n=X^{(n)}_ {12}\in\mathcal A$. Then $\Vert T_n\Vert \le\Vert X^{(n)}\Vert \le1$ and $T_n\xi\to T\xi$ for every $\xi$, by applying $X^{(n)}$ to $0\oplus\xi$. $\blacksquare$
