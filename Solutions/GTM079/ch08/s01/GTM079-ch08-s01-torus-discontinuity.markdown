# §8.1 — Discontinuity of the entropy map for toral automorphisms

**Label:** §8.1 — Discontinuity of the entropy map for toral automorphisms

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s01-the-entropy-map.tex#L71)

Consider the toral automorphism induced by $M=\begin{pmatrix}2&1\\1&1\end{pmatrix}$. Its eigenvalues are $\lambda=(3+\sqrt5)/2>1$ and $\lambda^{-1}$. For each $q$ the uniform probability $\nu_q$ on the finite rational grid $(q^{-1}\mathbb Z^2)/\mathbb Z^2$ is invariant because $M$ and its inverse are integer matrices and permute this grid. Every $\nu_q$ has entropy zero by finiteness of its support. Uniform Riemann sums give weak* convergence to Haar measure $m$.

Here is a direct positive lower bound for the Haar entropy. Use the flat metric and a finite Borel partition $\xi$ of diameter $c$ with $2c<1$ and $(1+\|M\|)c<1$. If $x,y$ share an atom of $\bigvee_{j=0}^{n-1}T^{-j}\xi$, choose short lifts $v_j$ of the respective differences $T^jy-T^jx$ of norm at most $c$. The integer vector $Mv_j-v_{j+1}$ has norm below one, so is zero. Therefore $v_j=M^jv_0$. In the orthonormal eigenbasis, the stable coordinate of $v_0$ has modulus at most $c$ and the unstable coordinate at most $c\lambda^{-(n-1)}$. With $x$ fixed in this atom, all its points lie in the projection of a rectangle of area at most $4c^2\lambda^{-(n-1)}$. Thus each atom has Haar mass at most this quantity. The Shannon entropy is at least the negative logarithm of the largest atom mass, giving rate at least $\log\lambda>0$. Hence $h_m(T)>0$ and the entropy map is discontinuous at $m$.

This verifies the source's example class using a specific positive-entropy toral automorphism. It is not a claim that every toral automorphism has a discontinuous entropy map.
