# Example 1.5 — compact quotients of bounded domains are Hodge

**Label:** Example 1.5 — compact quotients of bounded domains are Hodge

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch06-s01-hodge-manifolds.tex#L45)

Let $k_D$ be the diagonal Bergman kernel of a bounded domain. Its positive logarithmic Levi form gives the real positive closed form $\omega_D=(i/2\pi)\partial\bar\partial\log k_D$. For a biholomorphism $\gamma$ of $D$ the kernel transformation law is $k_D(\gamma z)=k_D(z)|\det D\gamma(z)|^{-2}$. Because the logarithm of the absolute square of a nowhere-zero holomorphic function is pluriharmonic, $\gamma^*\omega_D=\omega_D$. It follows that $\omega_D$ descends to the smooth quotient by the free properly discontinuous action.

A local coordinate top form $dz_1\wedge\cdots\wedge dz_n$ on the quotient is assigned squared norm $1/k_D(z)$ in a lifted chart. This transforms by the absolute square of the holomorphic coordinate Jacobian, exactly as a squared frame norm should. The resulting metric on $K_X$ has first Chern form $-(i/2\pi)\partial\bar\partial\log(1/k_D)=\omega_D$ in lifted coordinates. Thus the descended positive form represents $c_1(K_X)$ and is integral. The quotient is Hodge. This uses the normalized real form, correcting the omitted imaginary normalization in (1.1) and the reciprocal metric issue in the source's curvature computation.
