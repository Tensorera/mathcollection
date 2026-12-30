# GTM039 · 1.7.C

- **Statement:** [ch01-s07-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s07-ex01-exercises.tex)
- **Status:** Solved

Let $A$ be a $C^\ast$-algebra without identity and $A_1\supset A$ the $C^\ast$-algebra obtained by adjoining a unit (Exercise 1.1.H); $A$ is an ideal of $A_1$, and the norm of $A_1$ extends that of $A$.

**Corollary of 1.7.2.** *For every $z\ne0$ in $A$ there is an irreducible representation $\pi$ of $A$ on a Hilbert space $\mathcal H$ and a unit vector $\xi\in\mathcal H$ with $\Vert \pi(z)\xi\Vert =\Vert z\Vert$.* Proof: by the corollary for $A_1$ there are an irreducible representation $\pi_1$ of $A_1$ and a unit vector $\xi$ with $\Vert \pi_1(z)\xi\Vert =\Vert z\Vert$. Since $\pi_1(z)\ne0$, $\pi_1(A)\neq0$, and by Theorem 1.3.4 the restriction $\pi=\pi_1|_ A$ to the ideal $A$ is irreducible.

**Theorem 1.7.3.** *$A$ is isometrically $\ast$-isomorphic to a $C^\ast$-algebra of operators.* Proof: by the theorem for $A_1$ there is an isometric $\ast$-isomorphism $\sigma$ of $A_1$ onto a $C^\ast$-algebra of operators. The restriction $\sigma|_ A$ is isometric, and $\sigma(A)$ is complete, hence closed, so it is a $C^\ast$-algebra of operators. (Or directly: the direct sum of the representations $\pi$ from the corollary, one for each $z\neq0$, is isometric.) $\blacksquare$
