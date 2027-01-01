# Theorem 3.5

**Label:** Theorem 3.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch03-s03-group-rotations.tex#L18-L26) · [Theorem 3.1](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch03-s01-eigenvalues-and-eigenfunctions.tex#L10-L36)

For every character $\gamma$ of the compact abelian group, $\gamma(ag)=\gamma(a)\gamma(g)$. The characters form an orthonormal basis in $L^2$ of normalized Haar measure, so the ergodic rotation has discrete spectrum.

Let $f\ne0$ satisfy $U_Tf=\lambda f$. Completeness supplies some character $\gamma$ with $\langle f,\gamma\rangle\ne0$. Preservation of inner products gives $\langle f,\gamma\rangle=\lambda\overline{\gamma(a)}\langle f,\gamma\rangle$, forcing $\lambda=\gamma(a)$. Since $\gamma$ has modulus one, $f/\gamma$ belongs to $L^2$ and is invariant. Ergodicity makes it constant almost everywhere. Thus all eigenfunctions are constant multiples of characters, and the eigenvalue set is exactly $\{\gamma(a):\gamma\in\widehat G\}$.

The orthogonality invoked in line 26 is Theorem 3.1(ii). The printed reference to part (iv) concerns the group property instead.
