# Section 7.3, real spectral theorem verification

**Label:** Section 7.3, real spectral theorem verification

**Status:** Solved

[Details left to the reader](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s03-the-spectral-theorem-for-self-adjoint-operators.tex#L152) · [Theorem 7.17](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch07-s03-the-spectral-theorem-for-self-adjoint-operators.tex#L8) · [Exercise 5.32](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch05-s03-ex01-exercises.tex#L19)

Let $H_{\mathbb C}=H+iH$ and $K(x+iy)=x-iy$. The complexification $T_{\mathbb C}$ is self-adjoint by Exercise 5.32, and $K$ preserves its domain and commutes with its action. By the complex spectral theorem it has a unique spectral family $F$. In the first spectral integral on line 152 the represented operator should be $T_{\mathbb C}$, since the integral acts on the complexification.

The family $G(t)=KF(t)K$ consists of complex-linear orthogonal projections. Conjugation preserves the projection order, strong limits and endpoint limits, so this is another spectral family. For real-valued step functions $v$, direct evaluation gives $\widehat G(v)=K\widehat F(v)K$. Passage to bounded real functions and then to the identity by truncation gives $\widehat G(\mathrm{id})=KT_{\mathbb C}K=T_{\mathbb C}$. For the unbounded step, the scalar measures satisfy $\rho^G_x=\rho^F_{Kx}$, proving equality of the corresponding integrability domains. Uniqueness implies $G=F$.

Thus every $F(t)$ commutes with $K$ and preserves its fixed real subspace $H$. The restrictions $E(t)=F(t)|_H$ inherit all spectral-family axioms. For real vectors the scalar measures of $E$ and $F$ agree, so $D(\widehat E(\mathrm{id}))=D(T_{\mathbb C})\cap H=D(T)$. Real step approximation then gives $\widehat E(\mathrm{id})=T$. Conversely the complexification of any other real spectral family representing $T$ represents $T_{\mathbb C}$, by the same real step approximations and the sum of the two coordinate squared norms. Complex uniqueness forces its equality with $F$, and restriction proves real uniqueness.
