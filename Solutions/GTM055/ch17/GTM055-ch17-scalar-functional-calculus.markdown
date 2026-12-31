# Chapter 17 · Scalar functional calculus

**Label:** The rationale of this definition is best seen by considering the special case $\mathcal{A} = \mathbb{C}$.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L1080-L1086)

**Status:** Solved

For $\alpha\in\mathbb C$, the scalar $\lambda-\alpha$ is invertible exactly when $\lambda\ne\alpha$. Thus the spectrum is $\{\alpha\}$ and the resolvent is $(\lambda-\alpha)^{-1}$. An oriented envelope $\gamma$ in the domain of $f$ has winding number one at $\alpha$ and zero outside the domain. The scalar Cauchy integral formula gives

$$\frac1{2\pi i}\int_\gamma f(\zeta)R_\alpha(\zeta)\,d\zeta=\frac1{2\pi i}\int_\gamma\frac{f(\zeta)}{\zeta-\alpha}\,d\zeta=f(\alpha).$$

Consequently the calculus agrees with ordinary evaluation in the scalar algebra.
