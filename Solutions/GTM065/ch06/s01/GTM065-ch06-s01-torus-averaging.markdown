# Equation (1.6) — averaging a Hodge form over a complex torus

**Label:** Equation (1.6) — averaging a Hodge form over a complex torus

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch06-s01-hodge-manifolds.tex#L108)

Let $T_a$ be translation by $a\in X$ and normalize Haar measure to total mass one. Put $\hat\omega=\int_XT_a^*\omega\,d\mu(a)$. Translation invariance of the measure makes $\hat\omega$ invariant, so its coefficients in the standard coframe are constants $\hat h_{jk}=\int_Xh_{jk}\,d\mu$. They are Hermitian, and for every nonzero vector $v$ the integral of $h_a(v,v)$ is strictly positive. Thus the averaged matrix is positive definite. Differentiation under the integral gives closedness and the type is unchanged.

Every translation is homotopic to the identity by translating along a path from zero to $a$. Therefore $\int_CT_a^*\omega=\int_C\omega$ for every cycle $C$, and integration in $a$ gives the same equality for $\hat\omega$. In particular all periods remain integral. The parallelogram computation yields (1.5) with the constant averaged coefficients. The alternating form is nondegenerate because its value on $(v,Jv)$ is positive, so its matrix on the real period basis is nonsingular. The converse matrix calculation now yields Riemann's conditions. This proves the implication from existence of any Hodge form, including a normalized projective pullback.
