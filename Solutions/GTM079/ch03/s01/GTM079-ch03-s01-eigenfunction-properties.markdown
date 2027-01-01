# Theorem 3.1 (i)–(iv)

**Label:** Theorem 3.1 (i)–(iv)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch03-s01-eigenvalues-and-eigenfunctions.tex#L10-L36)

Let $U=U_T$ and assume $T$ is ergodic.

**(i)** If $Uf=\lambda f$ and $f\ne0$, the isometry identity gives $\|f\|_2=|\lambda|\|f\|_2$, hence $|\lambda|=1$. Then $|f|\circ T=|f|$ almost everywhere. Ergodicity makes $|f|$ constant almost everywhere, and that constant is positive because $f\ne0$. The hat on $\lambda$ at line 12 is extraneous.

**(ii)** For eigenfunctions $f,g$ of eigenvalues $\lambda,\mu$, inner-product preservation gives $\langle f,g\rangle=\lambda\overline\mu\langle f,g\rangle$. Distinct unit-modulus eigenvalues have $\lambda\overline\mu\ne1$, so the inner product vanishes.

**(iii)** If the eigenvalues agree, $g$ has constant positive modulus almost everywhere. The quotient $f/g$ is therefore well-defined almost everywhere and bounded. Its composition with $T$ equals itself, since the common eigenvalue cancels. Ergodicity makes the quotient a constant $c$, giving $f=cg$ almost everywhere.

**(iv)** Constants give eigenvalue $1$. For any eigenvalues $\lambda,\mu$, take corresponding nonzero eigenfunctions $f,g$. By (i), $f\overline g$ is bounded and has constant positive modulus, so it is a nonzero $L^2$ function. It satisfies $U(f\overline g)=\lambda\overline\mu f\overline g$. Thus the eigenvalues are closed under quotients and form a subgroup of the circle.
