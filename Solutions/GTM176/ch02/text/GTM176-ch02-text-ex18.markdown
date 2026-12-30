# GTM176 · Exercise 2.18

- **Statement:** [ch02-s08-riemannian-submanifolds.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s08-riemannian-submanifolds.tex)
- **Status:** Solved

**Line bundle.** Let $p\in\partial M$ and choose smooth boundary coordinates $(x^1,\dots,x^n)$ on a neighborhood $U$ of $p$ in $M$, with $M$ given by $x^n\ge0$. Apply the Gram–Schmidt process (Proposition 2.8) to $(\partial_1,\dots,\partial_n)$. We get a smooth orthonormal frame $(E_i)$ on $U$ such that $E_1,\dots,E_{n-1}$ span $T_q\partial M$ for $q\in\partial M\cap U$, and $E_n=\sum_jc^j\partial_j$ with $c^n\gt 0$ (it is the normalized component of $\partial_n$ orthogonal to $\partial_1,\dots,\partial_{n-1}$). So at points of $\partial M\cap U$ the normal space to $\partial M$ is spanned by $E_n$, and $E_n|_ {\partial M}$ is a smooth local frame for the normal bundle. So the normal bundle is a smooth rank-1 bundle over $\partial M$.

**The outward normal.** The normal space at $q\in\partial M$ is one-dimensional, so it contains exactly two unit vectors, $\pm E_n|_ q$. A vector $v\in T_qM$ is inward-pointing if its $x^n$-component is positive and outward-pointing if it is negative; this does not depend on the choice of boundary coordinates (paragraph before Proposition B.17). So exactly one of the two, $-E_n|_ q$, is outward-pointing. Define $N_q$ to be this vector. $N$ is uniquely determined, defined on all of $\partial M$, and equal to $-E_n$ on $\partial M\cap U$; so it is smooth. $\blacksquare$
