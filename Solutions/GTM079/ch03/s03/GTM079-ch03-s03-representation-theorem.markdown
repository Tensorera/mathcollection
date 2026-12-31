# Theorem 3.6 (Representation Theorem)

**Label:** Theorem 3.6 (Representation Theorem)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch03-s03-group-rotations.tex#L34-L42) · [Discrete Spectrum Theorem](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch03-s02-discrete-spectrum.tex#L54-L60) · [Countable basis](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch00-s05-function-spaces.tex#L20)

Let $\Lambda$ be the eigenvalue subgroup of $T$, endowed with the discrete topology. Put $G=\widehat\Lambda$. This is compact abelian. By Pontryagin duality the characters of $G$ are exactly $e_\lambda(g)=g(\lambda)$ for $\lambda\in\Lambda$. The inclusion $a:\Lambda\to K$, $a(\lambda)=\lambda$, is a continuous character of the discrete group, hence an element of $G$.

Define $S(g)=ag$ and use normalized Haar measure. Then $U_Se_\lambda=e_\lambda(a)e_\lambda=\lambda e_\lambda$. These characters form a complete orthonormal basis, and only $e_1$ has eigenvalue one. Indeed, Fourier coefficient comparison for an invariant function annihilates every coefficient indexed by $\lambda\ne1$. Thus $S$ is ergodic and has discrete spectrum with precisely the eigenvalues $\Lambda$. Theorem 3.4 gives conjugacy of $S$ and $T$.

The compact group $G$ is metrizable exactly when $\widehat G\cong\Lambda$ is countable. Because the eigenspaces of $T$ are one-dimensional and its eigenfunctions span $L^2$, countability of $\Lambda$ is equivalent to separability of $L^2(m)$. A countable basis of measurable sets in the source's approximation sense gives this separability by rational simple approximation. Conversely, the subset of indicator functions of a separable metric $L^2$ space is separable, and $\|\chi_A-\chi_B\|_2^2=m(A\triangle B)$. A countable dense family of indicators therefore gives a countable basis of sets.

The dual of $G$ in line 36 is the double dual $\widehat{\widehat\Lambda}$, canonically isomorphic to $\Lambda$. The unadorned $A$ in line 42 denotes that eigenvalue group.
