# Chapter 16 · O.

**Label:** O.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L129-L135)

**Status:** Solved

Read the domain of the pairing as $\varphi\times\mathcal J$ and the two coordinate symbols $\xi_n^{(m)},\zeta_n^{(m)}$ as denoting the same entries. The finite support of the first argument makes the sum well-defined and bilinear. Coordinate vectors in either argument detect each nonzero entry of the other, giving separation.

Weak convergence implies coordinate convergence. If no common eventual support bound exists, choose increasing $m_k$ so that the last nonzero indices $n_k$ of $x_{m_k}$ strictly increase. Define a single sequence $y$ successively up to each $n_k$. Set newly encountered entries below $n_k$ to zero, then choose $y_{n_k}$ so that $\langle x_{m_k},y\rangle=k$, possible because its coefficient is nonzero. Later choices preserve earlier equations. This contradicts weak convergence.

Conversely the coordinate limits define a vector $x$ supported below the common eventual bound $N$. For every $y$ the tail of the sequence of pairings is a sum of the same $N$ coordinate terms. Passing to their limits gives $\langle x_m,y\rangle\to\langle x,y\rangle$.
