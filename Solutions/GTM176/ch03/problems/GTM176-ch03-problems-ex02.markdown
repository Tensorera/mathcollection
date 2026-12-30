# GTM176 · Problem 3-2

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

Let $q:\mathbb S^n\to\mathbb{RP}^n$ be the quotient map, a Riemannian covering. Every $A\in O(n+1)$ satisfies $A(-x)=-A(x)$, so it descends to a map $\overline A:\mathbb{RP}^n\to\mathbb{RP}^n$ with $\overline A\circ q=q\circ A$. It is a diffeomorphism (inverse $\overline{A^{-1}}$; smooth because $q$ is a local diffeomorphism) and an isometry, because $q$ is a local isometry and $A$ is an isometry.

Let $(b_i)$, $(c_i)$ be orthonormal bases of $T_y\mathbb{RP}^n$, $T_z\mathbb{RP}^n$. Choose $\widetilde y\in q^{-1}(y)$, $\widetilde z\in q^{-1}(z)$ and lift the bases to orthonormal bases of $T_{\widetilde y}\mathbb S^n$ and $T_{\widetilde z}\mathbb S^n$. By Proposition 3.2 there is $A\in O(n+1)$ taking one to the other. Then $d\overline A$ takes $(b_i)$ to $(c_i)$. $\blacksquare$
