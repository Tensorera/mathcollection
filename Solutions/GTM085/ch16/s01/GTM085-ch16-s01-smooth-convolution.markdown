# 16.1.3 (convolution representation and continuity)

**Label:** 16.1.3 (convolution representation and continuity)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s01-preliminaries.tex#L85)

For $|\phi(n)|\leq C(1+|n|)^k$, $k\geq0$ integral, the distribution $A$ given by $A(\psi)=\sum_n\phi(n)\widehat\psi(-n)$ has Fourier series (16.1.5). Thus $\widehat{A*f}=\phi\widehat f$ and uniqueness gives (16.1.4). Linearity is immediate. Translation introduces a scalar $e^{-ina}$ at each frequency, and convolution introduces another Fourier coefficient. Both commute with multiplication by $\phi(n)$.

For every integer $r\geq0$, integration by parts at nonzero frequencies yields

$$\|(A*f)^{(r)}\|_\infty\leq C_r(\|f\|_\infty+\|f^{(r+k+2)}\|_\infty),$$

since the nonzero summands are bounded by a constant times $|n|^{-2}\|f^{(r+k+2)}\|_\infty$. This proves continuity into $C^\infty$ and hence into each space receiving its continuous inclusion, in particular $C$, $L^p$ and $M$.
