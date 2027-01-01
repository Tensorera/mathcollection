# Theorem 3.4 (Discrete Spectrum Theorem)

**Label:** Theorem 3.4 (Discrete Spectrum Theorem)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch03-s02-discrete-spectrum.tex#L54-L106) · [Lemmas 3.2 and 3.3](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch03-s02-discrete-spectrum.tex#L12-L48) · [Theorem 2.10](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s05-spectral-isomorphism.tex#L50-L52)

Write $U_i=U_{T_i}$. The transformations are ergodic with orthonormal eigenbases.

**(i) implies (ii).** A unitary intertwiner carries every nonzero eigenvector to a nonzero eigenvector of the same eigenvalue. Its inverse gives the reverse inclusion.

**(iii) implies (i).** A conjugating measure-algebra isomorphism sends indicator classes to indicator classes and induces a unitary on $L^2$. On indicators it intertwines the two Koopman operators by the conjugacy identity. Density gives intertwining everywhere, as in Theorem 2.9.

**(ii) implies (i).** Let $\Lambda$ be the common eigenvalue group. By Theorem 3.1 choose a unit-modulus eigenfunction $f_\lambda$ for $T_1$ and $g_\lambda$ for $T_2$ for each $\lambda\in\Lambda$. Distinct eigenvalues are orthogonal and each eigenspace is one-dimensional. Discrete spectrum therefore makes these two families complete orthonormal bases. Sending $g_\lambda$ to $f_\lambda$ preserves the norm of every finite linear combination. Its extension is isometric and onto since its closed range contains the first basis. The equality $WU_2g_\lambda=\lambda f_\lambda=U_1Wg_\lambda$ extends by continuity to all vectors.

**(ii) implies (iii).** The phases of the basis vectors must now be chosen consistently. For each system let $H_i$ be the abelian multiplicative group of equivalence classes of unit-modulus eigenfunctions, and let $K$ be its subgroup of constant unit-modulus functions. The eigenvalue map $H_i\to\Lambda$ is onto, with kernel $K$ by ergodicity. The circle $K$ is divisible since every element has an $n$th root for every $n>0$. Lemma 3.3 gives a retraction $p_i:H_i\to K$. Every fiber of the eigenvalue map has exactly one member of $\ker p_i$: for $h$ in the fiber use $h/p_i(h)$, and uniqueness follows because $K\cap\ker p_i=\{1\}$. Choose those representatives. Their uniqueness gives $f_\lambda f_\mu=f_{\lambda\mu}$ and $g_\lambda g_\mu=g_{\lambda\mu}$, with the identity representatives equal to one.

Construct $W$ as above using these choices. It preserves multiplication on the finite eigenfunction span. For a finite-span $u$ and arbitrary $v\in L^2$, approximation of $v$ by finite-span functions gives $W(uv)=(Wu)(Wv)$ in $L^2$, because both $u$ and $Wu$ are bounded.

Now let $h$ be bounded. Taking $v=h$ in this identity shows for every finite-span $u$ that

```math
\|(Wh)(Wu)\|_2=\|hu\|_2\le\|h\|_\infty\|Wu\|_2.
```

The vectors $Wu$ are dense. For any $z\in L^2$, take such vectors converging to $z$ in $L^2$ and along a subsequence almost everywhere. Fatou's lemma gives $\|(Wh)z\|_2\le\|h\|_\infty\|z\|_2$. Lemma 3.2 implies that $Wh$ is bounded. The same proof for $W^{-1}$ gives the inverse boundedness property. Finally approximate an arbitrary $u\in L^2$ by finite-span vectors in $W(uh)=(Wu)(Wh)$. Boundedness of $h$ and $Wh$ permits passage to the limit. This establishes multiplicativity in particular for every pair of bounded functions.

Thus the unitary intertwines the Koopman operators, preserves bounded functions in both directions and preserves their products. Theorem 2.10 gives conjugacy. All three assertions are equivalent.
