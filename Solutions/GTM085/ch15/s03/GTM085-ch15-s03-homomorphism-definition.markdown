# 15.3.6 (definition of the convolution homomorphism)

**Label:** 15.3.6 (definition of the convolution homomorphism)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s03-further-inequalities-involving-sidon-sets.tex#L189-L201)

Interpret the convention at infinity as $\widehat f(\infty)=0$. For $f\in L^1$, the sequence $a(n)=\widehat f(\alpha(n))$ is bounded by $\|f\|_1$. It therefore defines a periodic distribution via $\langle T_\alpha f,v\rangle=\sum_na(n)\widehat v(-n)$ for smooth test functions $v$, whose Fourier coefficients decay rapidly. This gives the advertised transform and proves linearity. Since $\widehat{f*g}(m)=\widehat f(m)\widehat g(m)$ at finite indices and both sides vanish at infinity under the convention, we have $\widehat{T_\alpha(f*g)}=\widehat{T_\alpha f}\widehat{T_\alpha g}$. Distributional Fourier uniqueness proves the convolution homomorphism identity.

If the resulting map takes $L^p$ into $L^q$ for $p,q\geq1$, it has closed graph there. Indeed convergence in either norm entails convergence of each Fourier coefficient, and the defining identity then passes to graph limits. The closed graph theorem gives boundedness.
