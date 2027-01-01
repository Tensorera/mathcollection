# Example 5.7 — harmonic representation with holomorphic bundle coefficients

**Label:** Example 5.7 — harmonic representation with holomorphic bundle coefficients

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s05-elliptic-complexes.tex#L227) · [Bundle Dolbeault theorem](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch02-s03-cohomology-theory.tex#L544)

The displayed operator at line 229 contains $\partial^*\bar\partial$ as its second term. This has bidegree $(-1,1)$ when defined using the corresponding complex differential, so it does not in general map $(p,q)$-forms to $(p,q)$-forms. For a holomorphic bundle the given Dolbeault complex directly supplies $\bar\partial_E$ and its adjoint. Its Laplacian is $\bar\Box_E=\bar\partial_E\bar\partial_E^*+\bar\partial_E^*\bar\partial_E$.

The defect occurs even for the trivial line bundle on the flat elliptic curve $\mathbf C/(\mathbf Z+i\mathbf Z)$. On functions ($p=q=0$) both printed terms vanish because their adjoints would lower a zero index. Thus the literal kernel contains every smooth function, whereas the holomorphic functions are just the constants. Even the bidegree defect is realized. For $u=f\,dz$ with $f=\cos(2\pi x)$ and $z=x+iy$, $\bar\partial u=f_{\bar z}\,d\bar z\wedge dz$. Integration by parts in the flat metric gives $\partial^*\bar\partial u$ equal to a nonzero constant times $f_{\bar z\bar z}\,d\bar z$, which is not identically zero.

Read the harmonic-space subscript in the example as referring to the Dolbeault Laplacian above. With that correction, the symbol at a nonzero real covector is the exterior multiplication complex for $iv^{0,1}$ tensored with $I_E$, hence exact by contraction with a $(0,1)$-vector pairing to one with $iv^{0,1}$ (the latter is nonzero by reality). Contraction and wedge then anticommute to the identity, including at the endpoints. Choose smooth Hermitian metrics and a positive volume density. Writing $D=\bar\partial_E$, we have $D^2=0$ in holomorphic frames and $(\bar\Box_E u,u)=\|Du\|^2+\|D^*u\|^2$, so harmonic forms are closed and coclosed. Theorem 5.2 applies. A closed form $u$ decomposes as $Hu+\bar\partial_E\bar\partial_E^*Gu$, because Green commutation makes the other summand zero. A harmonic exact form $h=\bar\partial_Ev$ has $\|h\|^2=(v,\bar\partial_E^*h)=0$. Thus harmonic representatives exist uniquely.

Theorem II.3.20 identifies the resulting quotient with $H^q(X,\Omega^p(E))$. The harmonic space is finite dimensional by ellipticity on compact $X$, and its dimension is independent of the metrics by this identification. Consequently the finite alternating sum $\chi(E)=\sum_{q=0}^{\dim_{\mathbf C}X}(-1)^qh^{0,q}(E)$ is well defined. The literal Laplacian at line 229 does not give the asserted endomorphism.
