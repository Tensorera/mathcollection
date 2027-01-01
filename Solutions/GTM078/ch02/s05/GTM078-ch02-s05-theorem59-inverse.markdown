# II§5 Theorem 5.9, relational inverse verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s05-congruences-and-quotient-algebras.tex#L315-L341) · [Relational product convention](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch01-s04-complete-lattices-equivalence-relations-and-algebraic-lattices.tex#L34)

**Label:** II§5 Theorem 5.9, relational inverse verification

**Status:** Solved

For arbitrary relations $R,S$, the pair $(x,z)$ belongs to $(R\circ S)^{-1}$ iff there exists $y$ with $zRy$ and $ySx$. Equivalently $xS^{-1}y$ and $yR^{-1}z$ for some $y$. Thus $(R\circ S)^{-1}=S^{-1}\circ R^{-1}$. Inversion preserves inclusion because it merely exchanges the coordinates of every pair.

Apply this to $\theta_1\circ\theta_2\subseteq\theta_2\circ\theta_1$. The result is $\theta_2^{-1}\circ\theta_1^{-1}\subseteq\theta_1^{-1}\circ\theta_2^{-1}$. Each equivalence relation equals its inverse by symmetry. This proves the reverse inclusion and therefore equality of the two products.
