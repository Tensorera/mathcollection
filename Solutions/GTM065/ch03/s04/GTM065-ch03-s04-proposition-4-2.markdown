# Proposition 4.2 — equations (4.1)–(4.2)

**Label:** Proposition 4.2 — equations (4.1)–(4.2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s04-complex-line-bundles.tex#L33)

Choose a finite trivializing cover of $E^*$ by Proposition 4.1, frames on its members and a smooth subordinate partition of unity. Multiply every local frame member by its partition function and extend by zero, obtaining finitely many global dual sections $\xi_1,\ldots,\xi_N$. At every $x$ some partition function is positive, so their values span $E_x^*$.

Define $J_x(v)=(\xi_1(x)(v),\ldots,\xi_N(x)(v))$. This is injective because the dual sections span. In a local frame $J_x(v)=v^tM(x)$ using the matrix of (4.1). Thus $\Phi(x)=J_x(E_x)$ is the row space of a smooth full-rank matrix. A frame change multiplies the matrix by an invertible matrix on the left and leaves this space unchanged. Locally choose an invertible $r$-column minor. Normalization by its inverse expresses $\Phi$ in Grassmannian coordinates as smooth functions.

The map $v\mapsto(\pi(v),J_{\pi(v)}v)$ is therefore a smooth fibrewise isomorphism onto $\Phi^*U_{r,N}$. On each chosen minor its inverse recovers the input coordinates by multiplying the selected output coordinates by the inverse minor, proving smoothness. For rank zero one may take $N=1$ and the unique map to $G_{0,1}$.
