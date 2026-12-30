# GTM176 · Exercise 4.11

- **Statement:** [ch04-s04-existence-of-connections.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s04-existence-of-connections.tex)
- **Status:** Solved

By Proposition 4.6 every connection is given by (4.9), $\nabla_XY=\big(X(Y^k)+X^iY^j\Gamma_{ij}^k\big)E_k$, with $\Gamma_{ij}^kE_k=\nabla_{E_i}E_j$ smooth. Conversely let smooth functions $\Gamma_{ij}^k$ on $M$ be given and define $\nabla$ by (4.9). $\nabla_XY$ is a smooth vector field.

- *Linear over $C^\infty(M)$ in $X$:* both $X(Y^k)$ and $X^i$ are.
- *Linear over $\mathbb R$ in $Y$:* clear.
- *Product rule:* $\nabla_X(fY)=\big(X(fY^k)+X^ifY^j\Gamma_{ij}^k\big)E_k=f\nabla_XY+(Xf)Y^kE_k=f\nabla_XY+(Xf)Y$.

So $\nabla$ is a connection. Its coefficients are the given functions: $\nabla_{E_i}E_j=\big(E_i(\delta_j^k)+\Gamma_{ij}^k\big)E_k=\Gamma_{ij}^kE_k$. So the two correspondences are inverse to each other. $\blacksquare$
