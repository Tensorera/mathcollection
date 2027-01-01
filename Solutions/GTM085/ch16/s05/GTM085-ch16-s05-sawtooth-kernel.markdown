# 16.5.2 (the function β and the kernel formula (16.5.4))

**Label:** 16.5.2 (the function β and the kernel formula (16.5.4))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s05-a-theorem-of-kaczmarz-stein.tex#L28)

The periodic function $\beta(x)=\pi-x$ for $0<x<2\pi$ has mean zero and, by integration by parts, $\widehat\beta(n)=1/(in)$ for $n\ne0$. Thus it represents (16.5.3) and belongs to $L^\infty$. If $\phi\in(p,p)$ then also $\phi\in(p',p')$ by duality. Applying both operators to $\beta$ yields functions in $L^p$ and $L^{p'}$ with the same coefficients as $\Phi$, so both coincide with $\Phi$ by uniqueness.

Distributional differentiation gives $\widehat{D\Phi}(n)=in\widehat\Phi(n)$, equal to $\phi(n)$ at nonzero frequencies and zero at frequency zero. Adding the constant function $\phi(0)$ restores the missing coefficient. Thus $A=\phi(0)+D\Phi$ has transform $\phi$, and $U_\phi f=A*f$ by Fourier uniqueness. The term $\phi(0)$ here represents a constant density, not a point mass.
